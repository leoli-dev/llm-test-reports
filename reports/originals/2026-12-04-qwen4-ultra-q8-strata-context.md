# Qwen4-35B-A3B compared · Strata Ultra Q8 and Splash Q8_0

Both engines completed 512K on the same 128 GiB M5 Max and retrieved all five keys. The largest practical difference was the wait for the first content. At 512K, Strata took **16 min 40 s** and Splash took **3 min 10 s**, a saving of about **13 min 30 s**.

Each engine ran once per window with matching input hashes, zero cached tokens and 512 generated tokens. Strata used Ultra with MTP and Splash used GGUF Q8_0 with DFlash2. The same client timed first content. Throughput uses each engine’s own timing method.

## Time to first content (seconds, lower is better)

| Window | Strata | Splash | Time saved with Splash |
|---|---:|---:|---:|
| 128K | 217.69 | 32.54 | 185.15 s |
| 256K | 465.23 | 74.07 | 391.16 s |
| 512K | 1,000.23 | 190.14 | 810.09 s |

## Prompt processing (tok/s, higher is better)

| Window | Strata | Splash | Splash / Strata |
|---|---:|---:|---:|
| 128K | 599.9 | 4,012.7 | 6.69× |
| 256K | 562.5 | 3,532.9 | 6.28× |
| 512K | 523.7 | 2,754.9 | 5.26× |

## Output generation (tok/s, higher is better)

| Window | Strata | Splash | Splash / Strata |
|---|---:|---:|---:|
| 128K | 114.6 | 222.3 | 1.94× |
| 256K | 100.2 | 229.5 | 2.29× |
| 512K | 92.1 | 182.6 | 1.98× |

## Retrieval, context limits and smoke tests

Actual inputs were 130,552, 261,624 and 523,768 tokens. Both engines retrieved 5/5 keys and served a follow-up short request at every window. Both rejected a 524,368-token input at the 512K setting. Splash’s planner listed a 1M limit. The largest tested window was 512K.

| Smoke probe | Strata | Splash |
|---|---|---|
| Arithmetic | Pass | Pass, `391` |
| Item-code OCR | Pass | Pass, `JX-7419` |
| Two-image chart comparison | Pass | Format failure. Correctly identifies blue in prose and reaches the 64-token limit. |
| Tool name and SKU | Pass | Pass, `lookup_stock` for `TEST-279` |


These results compare one run per window with each engine's supported checkpoint, table quantization, vision and speculative decoder. Splash's server computes its throughput from request lifecycle timings. Client-side time to first content provides the directly matched latency measurement. [Matched per-request data](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-qwen4-comparison.json)

## Pi snow globe results

| Browser-verified item | Strata version | Splash version |
|---|---:|---:|
| Park areas | 9 | 9 |
| Attraction and feature entries | 90 | 51 |
| Character entries | 26 | 16 |
| Weather presets | 5 | 5 |
| Continuous zoom, photo mode, PNG export and 390 px layout | Passed | Passed |

The Strata page's expanded catalogue followed a dedicated coverage revision. The Splash catalogue identifies 16 character miniatures and has one attraction marked as index-only. Several entries navigate to a shared area. The comparison counts catalogue entries and representative geometry. The final Splash PNG was 1440 × 900, mobile drawer expand and collapse both passed, and the tested views showed no JavaScript errors. [Overview](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-pi-overview.png) · [Photo mode](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-pi-photo-mode.png) · [Mobile](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-pi-mobile.png) · [Browser evidence](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-pi-browser.json)

## Paired snow-globe screenshots · 2026-12-04

[Open the Strata snow globe](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/strata.html) · [Open the Splash snow globe](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/splash.html)

Both single-file HTML demos are the Pi test deliverables and bundle the same Three.js library. Thorium 156 matched weather and clock settings within each pair. The desktop viewport was 1440 × 900 and the mobile viewport 390 × 844, both at a pixel ratio of 1. The rear view uses an approximately 180° horizontal drag from each app's panorama. The close-up and photo rows use the apps’ respective controls and retain their generated camera framing. Select any image to open it at full size. [Screenshot settings and browser record](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/screenshot-protocol.json)

### What the screenshots show

- **Globe and park.** The Strata page uses a brighter glass highlight and brass-colored base, with a smaller park in its panorama. The Splash page uses a larger globe and higher-contrast buildings, with the weather and light controls stacked at the right.
- **Weather and light.** Both increase visible particle density from light to heavy snow. Strata's heavy snow also veils much of the park, while Splash keeps the buildings readable. Fog obscures the park in both. The dusk and night views show warmer lighting in Strata and a cooler blue tone in Splash.
- **Close-up and mobile.** Both relocate to the castle and provide a photo overlay. In the night photo pair, Strata frames a closer view with warm castle windows and Splash shows more of the surrounding rides. On mobile, Strata leaves weather and time controls visible while Splash puts them in its collapsible panel.

The comparison describes the two generated pages. The inference configurations, output details and repair paths differed.

#### Front · clear, 12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/01-clear-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/01-clear-strata.png" alt="Strata · Front · clear, 12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/01-clear-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/01-clear-splash.png" alt="Splash · Front · clear, 12:00" width="400"></a> |

#### Front · light snow, 12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/02-snow-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/02-snow-strata.png" alt="Strata · Front · light snow, 12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/02-snow-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/02-snow-splash.png" alt="Splash · Front · light snow, 12:00" width="400"></a> |

#### Front · heavy snow, 12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/03-blizzard-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/03-blizzard-strata.png" alt="Strata · Front · heavy snow, 12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/03-blizzard-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/03-blizzard-splash.png" alt="Splash · Front · heavy snow, 12:00" width="400"></a> |

#### Front · rain, 12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/04-rain-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/04-rain-strata.png" alt="Strata · Front · rain, 12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/04-rain-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/04-rain-splash.png" alt="Splash · Front · rain, 12:00" width="400"></a> |

#### Front · fog, 12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/05-fog-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/05-fog-strata.png" alt="Strata · Front · fog, 12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/05-fog-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/05-fog-splash.png" alt="Splash · Front · fog, 12:00" width="400"></a> |

#### Front · clear, 17:30

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/06-dusk-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/06-dusk-strata.png" alt="Strata · Front · clear, 17:30" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/06-dusk-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/06-dusk-splash.png" alt="Splash · Front · clear, 17:30" width="400"></a> |

#### Rear · light snow, 12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/07-rear-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/07-rear-strata.png" alt="Strata · Rear · light snow, 12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/07-rear-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/07-rear-splash.png" alt="Splash · Rear · light snow, 12:00" width="400"></a> |

#### Fantasyland close-up · clear, 12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/08-fantasyland-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/08-fantasyland-strata.png" alt="Strata · Fantasyland close-up · clear, 12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/08-fantasyland-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/08-fantasyland-splash.png" alt="Splash · Fantasyland close-up · clear, 12:00" width="400"></a> |

#### Miniature photo mode · light snow, 21:30

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/09-night-photo-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/09-night-photo-strata.png" alt="Strata · Miniature photo mode · light snow, 21:30" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/09-night-photo-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/09-night-photo-splash.png" alt="Splash · Miniature photo mode · light snow, 21:30" width="400"></a> |

#### Mobile panorama · light snow, 12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/10-mobile-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/10-mobile-strata.png" alt="Strata · Mobile panorama · light snow, 12:00" width="195"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/10-mobile-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/10-mobile-splash.png" alt="Splash · Mobile panorama · light snow, 12:00" width="195"></a> |

## Method and run records

The local inference host on December 4, 2026 was an Apple M5 Max (18 CPU cores, 40 GPU cores, 128 GiB unified memory). **Test-time OS** was macOS 27.2.1 (26B131). The runtime used Strata Terminal 0.2.27, Control 0.1.74.2, and Qwen4 Metal 0.1.74. The 28.08 GB Ultra weights used the 21.76 GB Q8_0 n-gram table, vision and MTP. Metal used INT8 KV with one request slot, Loop off and thinking off. [Strata 0.2.27](https://github.com/Niko1221/Strata/releases/tag/v0.2.27) · [Ultra Q8](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/tree/e41f3637798568c4e0f7844bf14c217bbbe0f69e)

## Smoke tests

| Probe | Result | Response |
|---|---|---|
| Arithmetic | ✓ | 391 |
| Item-code OCR | ✓ | JX-7419 |
| Two-image chart comparison | ✓ | Blue |
| Tool-call arguments | ✓ | [{'index': 0, 'id': 'call_c43a993e41da4683afa7cb63', 'type': 'function', 'function': {'name': 'lookup_stock', 'arguments': ''}}, {'index': 0, 'function': {'arguments': '{'}}, {'index': 0, 'function': {'arguments': '"sku":"'}}, {'index': 0, 'function': {'arguments': 'TEST'}}, {'index': 0, 'function': {'arguments': '-'}}, {'index': 0, 'function': {'a |

[ocr-card.png](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/ocr-card.png) · [chart-1.png](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/chart-1.png) · [chart-2.png](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/chart-2.png)

## Near-capacity performance

| Window | Actual input | Output | Retrieval | Prefill tok/s | Decode tok/s | First content in s | Peak sampled engine RSS GiB | Cached tokens | Short-request recovery |
|---|---|---|---|---|---|---|---|---|---|
| 128K | 130,552 | 512 | 5/5 | 599.9 | 114.6 | 217.69 | 14.9 | 0 | ✓ |
| 256K | 261,624 | 512 | 5/5 | 562.5 | 100.2 | 465.23 | 14.1 | 0 | ✓ |
| 512K | 523,768 | 512 | 5/5 | 523.7 | 92.1 | 1,000.23 | 10.6 | 0 | ✓ |

The boundary probe submitted 524,368 input tokens and received HTTP 400.

The previous Strata 256K stress test supplied the five-key methodology. Synthetic archives place keys near 1%, 25%, 50%, 75% and 99%. Each size starts a fresh server and uses a distinct archive. A server-side count leaves 512 output tokens and an eight-token margin. The prompt requests a JSON object with the keys, then extended SQL for decode measurement. Retrieval is the scored portion. All three responses wrapped the correct JSON in code fences. Sampled system swap stayed at 170.06 MiB. First content time is measured by the SSE client. Throughput is reported by the engine. RSS is the sampled peak.

This pass uses one sample per size and reaches this release's 512K cap for Ultra. Vision was tested in separate short requests. RSS samples cover the engine process. Total unified-memory use was not measured. The evidence includes errors, MTP acceptance counts and swap samples. Benchmark script SHA-256 dc8ebfd498ffffb19e18dc481b81208d7572000062d88935cbeea646c8f40659. [Per-request evidence](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/results.json) · [Reproduction script](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/bench.py)

The Strata launcher started 128K. When it prepared 256K, it dropped the Q8 selection and tried to fetch a Q4 n-gram table. That setup was stopped. The 256K and 512K servers use the verified 128K Q8 profile with only the maximum window and log path changed. The measured near-capacity requests all use the same weights and inference settings.

## Pi coding and browser baseline · 2026-12-04

Pi 1.7.0 used a 262,144-token window, a 32,768-token output cap and `medium` thinking. The Chinese task asked for a single HTML page with a Three.js winter miniature of Anaheim Disneyland Park. The finished page indexed nine areas, 90 attractions and 26 characters. Thorium verified five weather presets, night lighting, a zoom step of 0.1, photo mode, PNG download and a 390 px-wide layout. The page used procedural assets and bundled Three.js r160.1. A repair pass followed the initial tool-call output limit and browser errors. Packaging included applying Pi's generated edits with a whitespace correction. [Overview](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/strata-pi-overview.png) · [Photo mode](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/strata-pi-photo-mode.png)

## Splash compatibility check

The Strata test server was stopped after the Pi run. The isolated Splash 1.7.6 installer rejected the local Ultra file with a model-format error and rejected the Q8_0 PLE GGUF with `unsupported GGUF model architecture: strata-ple`. Strata uses a mixed-precision Ultra pack and a separate Q8_0 n-gram table. Splash's Qwen4 route uses a full Q8_0 GGUF checkpoint with a vision projector and the RadixArk DFlash2 draft. The two configurations differ in weight representation and speculative decoding. The selected comparison uses Qwen4 on both engines. [Ultra format probe](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-strata-compatibility.json) · [PLE GGUF probe](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/strata-ple-compatibility.json) · [Splash 1.7.6](https://github.com/incoai/splash/releases/tag/1.7.6)

## Splash 1.7.6 with Qwen4 Q8_0

The main checkpoint is the ggml-org Q8_0 GGUF at revision `06c1bf24df22f0045948928730f4ac8169a81f30`. The loader rejected its bundled Q8_0 vision projector because Splash accepts F16, BF16 or F32 projector tensors for this family. The successful run uses the Unsloth F16 projector for the same model and the RadixArk DFlash2 draft. The GGUF header identifies the per-layer token embedding table as IQ4_NL. The Strata run used Q8_0 for that table. Both engines used INT8 KV and one request slot. [Splash checkpoint](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/06c1bf24df22f0045948928730f4ac8169a81f30) · [F16 projector](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/85a51187d937d87d799be9a10fa30732ee31432c/mmproj-F16.gguf) · [Verified files and smoke output](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-qwen4-setup-and-smoke.json)

### Splash Pi run record

Pi 1.7.0 used the same initial task, a 262,144-token context and `medium` thinking under Splash. The engine logged `effort medium` and thinking on, and the arithmetic check returned 391 with 11 reasoning tokens. The first large write reached the 32,768-token output cap. Pi recovered by writing sections and produced the first runnable page.

Pi invoked Google Chrome for development screenshots despite the Thorium requirement. The initial run was stopped after 11 min 24 s. Two further Pi passes used file-only tools to fix a one-minute rounding error and a mobile drawer that opened but could not close. The final page bundles the same Three.js r160.1 library. Its browser evidence comes from Thorium 156.0.8078.28.
