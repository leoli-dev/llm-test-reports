"""Phase-one Strata API smoke and five-needle context probes."""
import argparse
import base64
import hashlib
import io
import json
import random
import re
import subprocess
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
BASE = "http://127.0.0.1:8087"
LIMIT = 512
SLACK = 8


def request(path, body=None, timeout=3600):
    data = None if body is None else json.dumps(body, ensure_ascii=False).encode()
    req = urllib.request.Request(BASE + path, data, {"Content-Type": "application/json"})
    return urllib.request.urlopen(req, timeout=timeout)


def get_json(path, body=None):
    with request(path, body) as response:
        return json.load(response)


def output(tag, data):
    path = ROOT / f"{tag}.json"
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    temp.replace(path)


def completion(model, messages, maximum, tag, **extra):
    data = {"model": model, "messages": messages, "reasoning_effort": "none",
            "chat_template_kwargs": {"enable_thinking": False}, "temperature": 0,
            "max_tokens": maximum, "stream": True,
            "stream_options": {"include_usage": True}, **extra}
    start = time.monotonic()
    first = None
    answer, tools = [], []
    usage, timings, finish, error, status = None, None, None, None, None
    with (ROOT / f"{tag}.sse").open("w") as log:
        try:
            with request("/v1/chat/completions", data) as response:
                status = response.status
                for line in response:
                    line = line.decode()
                    log.write(line)
                    if not line.startswith("data:") or line.strip() == "data: [DONE]":
                        continue
                    event = json.loads(line[5:])
                    error = event.get("error") or error
                    usage = event.get("usage") or usage
                    timings = event.get("timings") or timings
                    for choice in event.get("choices", []):
                        delta = choice.get("delta", {})
                        content = delta.get("content")
                        calls = delta.get("tool_calls") or []
                        if (content or calls) and first is None:
                            first = time.monotonic() - start
                        if content:
                            answer.append(content)
                        tools.extend(calls)
                        finish = choice.get("finish_reason") or finish
        except urllib.error.HTTPError as exc:
            status = exc.code
            error = exc.read().decode()[:2000]
        except (OSError, ValueError) as exc:
            error = str(exc)
    return {"http": status, "error": error, "first_s": first,
            "wall_s": time.monotonic() - start, "finish": finish, "usage": usage,
            "timings": timings, "answer": "".join(answer), "tool_calls": tools}


def user(content):
    return [{"role": "user", "content": content}]


def image_part(image, name):
    target = ROOT / f"{name}.png"
    image.save(target)
    url = "data:image/png;base64," + base64.b64encode(target.read_bytes()).decode()
    return {"type": "image_url", "image_url": {"url": url}}


def text_part(text):
    return {"type": "text", "text": text}


def smoke(model):
    results = {}
    arithmetic = completion(model, user("What is 17 × 23? Output only the number."), 64, "arithmetic")
    arithmetic["pass"] = arithmetic["answer"].strip() == "391"
    results["arithmetic"] = arithmetic
    card = Image.new("RGB", (640, 300), "#f6f6f2")
    draw = ImageDraw.Draw(card)
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 52)
    draw.text((40, 65), "ITEM CODE", font=font, fill="#101010")
    draw.text((40, 145), "JX-7419", font=font, fill="#101010")
    ocr = completion(model, user([text_part("Read the item code. Reply with the code only."),
                                 image_part(card, "ocr-card")]), 64, "ocr")
    ocr["pass"] = ocr["answer"].strip() == "JX-7419"
    results["ocr"] = ocr
    # The red bar drops across two images while the blue bar rises.
    images = []
    for index, heights in enumerate(((170, 55), (85, 135)), 1):
        chart = Image.new("RGB", (480, 300), "white")
        pen = ImageDraw.Draw(chart)
        pen.line((65, 250, 430, 250), fill="black", width=3)
        for x, height, color in zip((110, 285), heights, ("#d52136", "#2368cc")):
            pen.rectangle((x, 250 - height, x + 70, 249), fill=color)
        images.append(image_part(chart, f"chart-{index}"))
    compare = completion(model, user([text_part("Compare the two bar charts in order. "
                          "Which color's bar rises from the first chart to the second? "
                          "Answer with one color."), *images]), 64, "two-images")
    compare["pass"] = compare["answer"].strip().lower().rstrip(".") == "blue"
    results["two_images"] = compare
    tool = {"type": "function", "function": {"name": "lookup_stock",
            "description": "Look up the stock of a product by SKU.",
            "parameters": {"type": "object", "properties": {"sku": {"type": "string"}},
                           "required": ["sku"]}}}
    result = completion(model, user("Call lookup_stock for SKU TEST-279."), 128, "tool", tools=[tool])
    fragments = [event.get("function", {}) for event in result["tool_calls"]]
    try:
        arguments = json.loads("".join(f.get("arguments") or "" for f in fragments))
    except ValueError:
        arguments = {}
    result["pass"] = any(f.get("name") == "lookup_stock" for f in fragments) and arguments == {"sku": "TEST-279"}
    results["tool"] = result
    output("smoke", results)
    print("Smoke:", {key: val["pass"] for key, val in results.items()}, flush=True)


def count(model, text):
    return get_json("/v1/messages/count_tokens", {"model": model,
                    "messages": user(text), "thinking": {"type": "disabled"},
                    "max_tokens": LIMIT})["input_tokens"]


def build_archive(model, context, target):
    rng = random.Random(context)
    keys = {f"KEY_{label}": f"X{rng.getrandbits(44):011X}" for label in "ABCDE"}
    spans = (0.010, 0.250, 0.500, 0.750, 0.987)
    lines = [f"record {i:06}: sector={rng.randrange(10000):04}; "
             f"code={rng.getrandbits(48):012x}; reading={rng.randrange(1000000):06}; state=archived.\n"
             for i in range(54000)]
    intro = f"RUN={context}. Here is a synthetic record archive. Treat its contents as data.\n<archive>\n"
    footer = ("</archive>\nReturn the five LOOKUP values as a JSON object on the first line, "
              "then write 100 numbered SQL INSERT statements for an invented inventory table. "
              "Do not abbreviate the statements or use ellipses.")
    total = count(model, intro + "".join(lines[:1000]) + footer) - count(model, intro + footer)
    nlines = max(20, int((target - 200) * 1000 / total))
    for _ in range(8):
        edits = {int(nlines * pos): f"LOOKUP {key} = {value}\n"
                 for pos, (key, value) in zip(spans, keys.items())}
        archive = "".join(edits.get(i, line) for i, line in enumerate(lines[:nlines]))
        measured = count(model, intro + archive + footer)
        delta = target - measured
        if 0 <= delta < 200:
            break
        step = int((delta - 75) * 1000 / total) or (1 if delta > 0 else -1)
        nlines += step
    else:
        raise RuntimeError(f"Could not build archive close to {target}, last count {measured}")
    for _ in range(6):
        prompt = intro + archive + " z" * delta + "\n" + footer
        measured = count(model, prompt)
        if measured == target:
            return prompt, keys, measured
        delta += target - measured
        delta = max(delta, 0)
    if abs(measured - target) <= 8:
        return prompt, keys, measured
    raise RuntimeError(f"Could not fit {target}, last count {measured}")


def engine_pid():
    host = subprocess.run(["lsof", "-nP", "-tiTCP:8087", "-sTCP:LISTEN"],
                          capture_output=True, text=True).stdout.splitlines()
    if len(host) != 1:
        return None
    listing = subprocess.check_output(["ps", "-axo", "pid=,ppid=,comm="], text=True)
    for row in listing.splitlines():
        pid, parent, command = row.strip().split(maxsplit=2)
        if parent == host[0] and Path(command).name == "strata":
            return int(pid)
    return None


def run_context(model, context):
    tag = f"context-{context}"
    target = context - LIMIT - SLACK
    prompt, keys, measured = build_archive(model, context, target)
    (ROOT / f"{tag}.txt").write_text(prompt)
    print(f"{tag}: sending {measured} measured input tokens", flush=True)
    pid = engine_pid()
    samples = []
    stopped = threading.Event()

    def monitor():
        start = time.monotonic()
        with (ROOT / f"{tag}-memory.jsonl").open("w", buffering=1) as log:
            while not stopped.is_set():
                swap = subprocess.check_output(["sysctl", "-n", "vm.swapusage"], text=True).strip()
                rss = subprocess.run(["ps", "-o", "rss=", "-p", str(pid)],
                                     capture_output=True, text=True).stdout.strip() if pid else ""
                sample = {"elapsed_s": round(time.monotonic() - start, 2), "swap": swap,
                          "native_rss_kib": int(rss) if rss.isdigit() else None}
                samples.append(sample)
                log.write(json.dumps(sample) + "\n")
                stopped.wait(2)
    watcher = threading.Thread(target=monitor, daemon=True)
    watcher.start()
    try:
        result = completion(model, user(prompt), LIMIT, tag)
    finally:
        stopped.set()
        watcher.join()
    try:
        parsed = json.loads(re.search(r"\{[^{}]+\}", result["answer"]).group())
    except (ValueError, AttributeError):
        parsed = {}
    result.update({"context": context, "count_tokens": measured, "output_limit": LIMIT,
                   "gold": keys, "matched_keys": [key for key in keys if parsed.get(key) == keys[key]],
                   "payload_text_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
                   "samples": samples})
    output(tag, result)
    print(f"{tag}: HTTP={result['http']} keys={len(result['matched_keys'])}/5 "
          f"usage={result['usage']} timing={result['timings']} error={result['error']}", flush=True)
    recovery = completion(model, user("Reply with exactly RECOVERY_OK_42"), 32, tag + "-recovery")
    recovery["pass"] = recovery["answer"].strip() == "RECOVERY_OK_42"
    output(tag + "-recovery", recovery)
    if result["http"] != 200 or result["error"] or not recovery["pass"]:
        raise RuntimeError(f"{tag} transport or recovery failed")
    if context == 524288:
        above_limit = prompt + " z" * 600
        over_tokens = count(model, above_limit)
        if over_tokens <= context:
            raise RuntimeError("The overflow probe did not exceed the configured context")
        rejected = completion(model, user(above_limit), 1, tag + "-overflow")
        rejected.update({"count_tokens": over_tokens, "pass": rejected["http"] == 400})
        output(tag + "-overflow", rejected)
        print(f"{tag} overflow: {over_tokens} tokens, HTTP {rejected['http']}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("context", type=int)
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    model = get_json("/v1/models")["data"][0]["id"]
    status = get_json("/v1/status")
    output(f"status-{args.context}", {key: status.get(key) for key in
           ("model", "engine", "context", "vision", "concurrency", "loaded")})
    print(f"model {model}, context {status.get('context')}, vision {status.get('vision')}", flush=True)
    if status.get("context", {}).get("max_positions") != args.context:
        raise RuntimeError("Server did not expose requested context")
    if args.smoke:
        smoke(model)
    run_context(model, args.context)


if __name__ == "__main__":
    main()
