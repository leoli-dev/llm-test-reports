# NemoChonk Nano 95B Q8: nine-task local Splash replay

[English](2026-12-25-nemochonk-q8-splash.md) | [简体中文](2026-12-25-nemochonk-q8-splash_CN.md)

**CAP-NEMOCHONK-Q8** · 2026-12-25 · America/Toronto

Official telemetry covers **9/9** tasks. The three comparison models use their archived results.

**The Unity game failed playability acceptance and is incomplete.** Players cannot start the game from the title screen.

[CSV](../../assets/2026-12-25-nemochonk-q8-splash/comparison.csv) · [ZIP](../../assets/2026-12-25-nemochonk-q8-splash/performance.zip) · [SHA-256](../../assets/2026-12-25-nemochonk-q8-splash/evidence-manifest.json) · [Glimmer](2026-12-22-glimmer-15-q8-splash.md) · [Qwen4 / Flash Next](2026-12-06-qwen4-flash-next-splash.md)

## Test-time OS and method

Same MacBook Pro: M5 Max, 18 CPU and 40 GPU cores, 128 GiB, macOS 27.2.1 (26B131), AC power and automatic power mode. NemoChonk runs on Splash PR #1312 `705b26f1` with 524,288 tokens on client and server, 32,768 output tokens and a 96 GiB Metal cap. Unlike Glimmer on 1.9.1, NemoChonk uses its native BF16 cache option, automatic INT8 activations, resident experts and built-in MTP rather than Glimmer’s INT8 KV, BF16 activations and assistant predictor. Both clients request `medium`; NemoChonk Tekken maps it to `high`. The scored run uses Pi 1.7.0 and DSH 0.3.0-rc.4, matching the baseline versions. Third-party Pi extensions and MCP are disabled and DSH uses workspace-write, and the evidence records installed toolchain differences rather than implying exact toolchain parity. The first Pi 1.12.0 trial was aborted and excluded, with the service restarted before scoring. Only one model is loaded.

The scored runs span 2026-12-25 17:56:01 to 2026-12-25 22:31:01 Toronto time, including calendar gaps for interruptions and waits. Engine thermal state at task start was fair × 7, nominal × 2.

The replay uses the Glimmer served prompts, order, odd Pi/even DSH split and timeboxes. Weighted prefill is uncached tokens divided by summed server own-prefill time. Weighted decode uses emitted tokens divided by estimated summed per-request decode time. TTFT is server-side. The CSV carries CPU, GPU, host memory, swap, process RSS, Metal and distribution columns. Throughput uses completed requests and includes reasoning tokens.

The three baselines reuse their archived results: Glimmer and Qwen4 were configured for 524,288 tokens and Flash Next for 262,144. Glimmer used Splash 1.9.1; Qwen4 and Flash Next used 1.7.7. The configured limit is not a measured window-fill result; the largest request input for each task is below.

| Configuration and measurement | NemoChonk | Glimmer | Qwen4 | Flash Next |
|---|---|---|---|---|
| Splash | PR #1312 | 1.9.1 | 1.7.7 | 1.7.7 |
| Context limit (tokens) | 524,288 | 524,288 | 524,288 | 262,144 |
| Model files (GiB) | 61.95 | 36.33 | 47.21 | 89.21 |
| Longest observed input (tokens) | 208,201 | 63,214 | 291,609 | 232,502 |
| Peak host memory (GiB) | 115.99 | 93.76 | 120.30 | 121.59 |
| Peak Metal allocation (GiB) | 62.37 | 47.94 | 88.40 | 95.02 |
| Peak swap (MB) | 14,195.19 | 8,815.38 | 170.06 | 1,698.50 |

The nine served prompts, scoring rubric, and four-language verifier are byte-identical to the Glimmer archive. Web acceptance used Ego Lite Chromium and kept the original rubric and features under test. The telemetry script has a different file hash. The comparisons use the Glimmer CSV fields. The evidence bundle records both sets of checksums in `protocol.json`.

## Four-model comparison

| Model | Runs | Score | Paired review | Seconds | Prefill(tok/s) | Decode(tok/s) | TTFT(ms) |
|---|---|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B UD-Q8_K_XL | 9/9 | 711 / 900 | 79.42 | 12999.22 | 1423.36 | 55.04 | 2181.9 |
| Muse Glimmer 1.5 Q8 | 9/9 | 701 / 900 | 70.58 | 4219 | 536.46 | 58.5 | 1700.3 |
| Qwen4 35B Q8 | 9/9 | 750 / 900 | 85.71 | 9908 | 2403.37 | 124.18 | 1098.79 |
| Qwen3.8 Flash Next UD-IQ4_XS | 9/9 | 734 / 900 | 87.71 | 15889 | 986.99 | 68.51 | 1424.07 |

### Original rubric by task (100 points each)

| Task | NemoChonk | Glimmer | Qwen4 | Flash Next |
|---|---|---|---|---|
| 01-math | 0 | 62 | 0 | 0 |
| 02-coding | 100 | 100 | 97 | 100 |
| 03-spa-tools | 89 | 77 | 91 | 94 |
| 04-complex-web-orchestrated | 93 | 84 | 94 | 86 |
| 05-web-2d-animation | 86 | 70 | 94 | 89 |
| 06-web-3d-scene | 84 | 76 | 93 | 87 |
| 07-threejs-game | 85 | 82 | 93 | 96 |
| 08-blender-interior | 90 | 68 | 92 | 84 |
| 09-unity-game | 84 | 82 | 96 | 98 |

**03 first attempt interrupted.** The last sample is at 2026-12-25T23:36:32Z, approximately 991.5 seconds into sampling. The service, batch and sampler stopped for an unconfirmed reason. This attempt is excluded from scoring and official telemetry.

**03 second attempt paused by request.** The final sample is at 2026-12-26T00:15:24Z. The archive retains 852 host samples and 53 completed requests outside scoring and official telemetry. The resumed run began in an empty directory with a fresh Splash session and cache.

**04.** The 60-minute wall limit was reached. DSH returned exit code 0 after receiving the termination signal. The DSH routing audit verified that all 4 child sessions used NemoChonk with no reasoning overrides.

**08 Blender rendering.** The submitted scene audit reports CYCLES, GPU_METAL, and 128 samples.

### Per-task performance across four models

Each cell lists NemoChonk, Glimmer, Qwen4, and Flash Next in that order.

| Task | Elapsed (s) | Weighted prefill (tok/s) | Weighted decode (tok/s) | Mean TTFT (ms) | Peak Metal (GiB) |
|---|---|---|---|---|---|
| 01-math | 308.18 / 268 / 143 / 331 | 2763.01 / 1244.41 / 3861.45 / 2050.92 | 106.6 / 73.9 / 230.8 / 99.3 | 549.29 / 1272.9 / 405.35 / 756.79 | 62.31 / 33.88 / 37.87 / 63.95 |
| 02-coding | 1130.071 / 413 / 1145 / 2100 | 1564.0 / 523.84 / 2134.26 / 867.7 | 39.35 / 44.58 / 113.45 / 56.25 | 4600.76 / 1541.13 / 297.62 / 1996.91 | 62.31 / 37.03 / 46.73 / 72.79 |
| 03-spa-tools | 1457.078 / 504 / 1028 / 1382 | 1504.47 / 557.08 / 2048.68 / 880.78 | 88.34 / 73.91 / 184.2 / 94.11 | 1040.7 / 676.15 / 267.46 / 487.27 | 62.35 / 38.61 / 53.41 / 82.47 |
| 04-complex-web-orchestrated | 3600.075 / 761 / 2162 / 3601 | 1337.64 / 480.07 / 2591.43 / 904.71 | 40.83 / 49.51 / 94.22 / 48.0 | 2187.03 / 2535.49 / 2495.6 / 3321.61 | 62.35 / 42.86 / 71.85 / 94.76 |
| 05-web-2d-animation | 982.433 / 300 / 372 / 644 | 1531.61 / 477.87 / 1987.8 / 964.4 | 87.76 / 63.1 / 160.85 / 86.94 | 1976.45 / 3218.97 / 352.61 / 2315.92 | 62.35 / 43.66 / 73.55 / 94.76 |
| 06-web-3d-scene | 1515.425 / 521 / 2495 / 2701 | 1129.32 / 481.01 / 2490.12 / 1324.8 | 68.36 / 71.66 / 150.79 / 88.18 | 2078.34 / 1592.11 / 1280.37 / 1583.19 | 62.37 / 45.58 / 82.81 / 95.01 |
| 07-threejs-game | 952.428 / 320 / 598 / 2183 | 1557.2 / 888.61 / 1738.32 / 909.75 | 86.44 / 70.53 / 158.01 / 93.07 | 931.14 / 1563.66 / 175.42 / 526.5 | 62.37 / 46.53 / 85.94 / 95.02 |
| 08-blender-interior | 1348.193 / 516 / 1250 / 1536 | 1546.72 / 546.19 / 2393.4 / 911.98 | 63.83 / 68.09 / 150.3 / 88.93 | 2068.25 / 1182.04 / 412.93 / 619.44 | 62.37 / 47.94 / 88.05 / 95.02 |
| 09-unity-game | 1705.336 / 616 / 715 / 1411 | 1963.44 / 631.98 / 2214.2 / 1040.76 | 73.12 / 58.89 / 159.51 / 110.88 | 967.93 / 1165.65 / 275.55 / 343.35 | 62.37 / 35.31 / 88.4 / 95.02 |

## Per-task telemetry

<img src="../../assets/2026-12-25-nemochonk-q8-splash/traces.svg" width="1080" height="810" alt="CPU, GPU, RAM, and Metal traces for closed tasks">

| Task | Score | Seconds | Requests | Samples | Longest input | Weighted prefill | Weighted decode | Mean TTFT(ms) | Peak Metal(GiB) | Peak in-flight |
|---|---|---|---|---|---|---|---|---|---|---|
| 01-math | 0 | 308.18 | 1 | 295 | 1443 | 2763.01 | 106.6 | 549.29 | 62.31 | 1 |
| 02-coding | 100 | 1130.071 | 136 | 1012 | 59146 | 1564.0 | 39.35 | 4600.76 | 62.31 | 4 |
| 03-spa-tools | 89 | 1457.078 | 114 | 1327 | 170952 | 1504.47 | 88.34 | 1040.7 | 62.35 | 1 |
| 04-complex-web-orchestrated | 93 | 3600.075 | 411 | 3077 | 208201 | 1337.64 | 40.83 | 2187.03 | 62.35 | 4 |
| 05-web-2d-animation | 86 | 982.433 | 49 | 902 | 145021 | 1531.61 | 87.76 | 1976.45 | 62.35 | 1 |
| 06-web-3d-scene | 84 | 1515.425 | 78 | 1228 | 177639 | 1129.32 | 68.36 | 2078.34 | 62.37 | 1 |
| 07-threejs-game | 85 | 952.428 | 74 | 886 | 102237 | 1557.2 | 86.44 | 931.14 | 62.37 | 1 |
| 08-blender-interior | 90 | 1348.193 | 75 | 1180 | 139717 | 1546.72 | 63.83 | 2068.25 | 62.37 | 2 |
| 09-unity-game | 84 | 1705.336 | 66 | 1495 | 120575 | 1963.44 | 73.12 | 967.93 | 62.37 | 1 |

### Throughput and latency

| Task | Prefill weighted / cold | Prefill p50 / max | Decode weighted | Decode p50 / p95 / max | tok/cycle | First TTFT | Cold mean TTFT | TTFT mean / p50 / p95 / max |
|---|---|---|---|---|---|---|---|---|
| 01-math | 2763.01 / 2763.01 | 2763.01 / 2763.01 | 106.6 | 106.6 / 106.6 / 106.6 | 2.5 | 549.286 | 549.29 | 549.29 / 549.29 / 549.29 / 549.29 |
| 02-coding | 1564.0 / 1779.45 | 1287.51 / 2912.32 | 39.35 | 35.0 / 116.83 / 190.7 | 2.25 | 4738.8 | 54319.57 | 4600.76 / 1050.03 / 14736.45 / 132253.0 |
| 03-spa-tools | 1504.47 / 3173.63 | 1446.57 / 3173.63 | 88.34 | 95.1 / 160.82 / 200.0 | 3.18 | 1589.57 | 1589.57 | 1040.7 / 520.76 / 3164.64 / 7310.03 |
| 04-complex-web-orchestrated | 1337.64 / 2021.45 | 1067.77 / 2986.68 | 40.83 | 37.7 / 84.2 / 175.8 | 2.21 | 3419.38 | 6761.19 | 2187.03 / 907.64 / 8758.62 / 60536.2 |
| 05-web-2d-animation | 1531.61 / 2909.19 | 1507.82 / 2909.19 | 87.76 | 90.7 / 138.92 / 156.5 | 2.76 | 1652.98 | 1652.98 | 1976.45 / 1364.04 / 7425.92 / 14534.1 |
| 06-web-3d-scene | 1129.32 / 2272.03 | 1168.92 / 2294.97 | 68.36 | 78.45 / 123.74 / 139.5 | 3.09 | 4069.32 | 4069.32 | 2078.34 / 805.11 / 6272.98 / 13374.6 |
| 07-threejs-game | 1557.2 / 2236.75 | 1417.41 / 2236.75 | 86.44 | 86.45 / 116.68 / 146.8 | 2.61 | 2199.03 | 2199.03 | 931.14 / 421.63 / 2875.06 / 5481.58 |
| 08-blender-interior | 1546.72 / — | 1358.78 / 3134.52 | 63.83 | 73.3 / 132.26 / 157.1 | 2.54 | 1224.5 | — | 2068.25 / 1076.84 / 8364.95 / 16930.3 |
| 09-unity-game | 1963.44 / 2990.88 | 1710.36 / 3241.01 | 73.12 | 109.0 / 172.57 / 245.3 | 2.9 | 1798.36 | 1798.36 | 967.93 / 479.06 / 3554.19 / 5887.25 |

### Host and engine resources

| Task | CPU avg / p95 / peak % | Splash CPU avg / peak % | GPU avg / p95 / peak % | Renderer avg % | Tiler avg % | RAM avg / peak GiB | RAM avg / peak % | Nonfree peak GiB | Swap peak MB | RSS peak GiB | Metal avg GiB | Metal peak GiB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-math | 10.91 / 22.59 / 48.67 | 0.45 / 2.1 | 96.95 / 98.0 / 98.0 | 33.0 | 0.25 | 110.07 / 112.44 | 86.0 / 87.84 | 127.87 | 14195.19 | 0.13 | 62.31 | 62.31 |
| 02-coding | 39.26 / 66.71 / 87.98 | 1.84 / 21.0 | 94.9 / 99.0 / 100.0 | 36.06 | 0.3 | 110.04 / 112.7 | 85.97 / 88.05 | 127.88 | 14195.19 | 0.17 | 62.31 | 62.31 |
| 03-spa-tools | 26.04 / 42.01 / 91.64 | 0.77 / 22.9 | 95.45 / 99.0 / 100.0 | 45.88 | 2.66 | 109.39 / 114.72 | 85.46 / 89.63 | 127.88 | 14169.81 | 0.31 | 62.31 | 62.35 |
| 04-complex-web-orchestrated | 30.7 / 71.96 / 100.0 | 1.06 / 30.8 | 96.53 / 99.0 / 100.0 | 49.76 | 2.19 | 107.4 / 114.11 | 83.9 / 89.15 | 127.89 | 14169.81 | 0.28 | 62.31 | 62.35 |
| 05-web-2d-animation | 27.47 / 41.55 / 69.09 | 0.72 / 22.3 | 97.44 / 99.0 / 100.0 | 68.78 | 3.89 | 107.63 / 111.25 | 84.09 / 86.92 | 127.88 | 14145.81 | 0.4 | 62.31 | 62.35 |
| 06-web-3d-scene | 42.63 / 76.54 / 99.99 | 0.93 / 32.2 | 94.36 / 99.0 / 100.0 | 73.68 | 5.68 | 109.79 / 115.99 | 85.77 / 90.61 | 127.9 | 14145.81 | 0.47 | 62.32 | 62.37 |
| 07-threejs-game | 26.18 / 35.81 / 64.51 | 0.72 / 13.6 | 96.97 / 98.75 / 100.0 | 64.94 | 4.28 | 109.57 / 111.42 | 85.6 / 87.05 | 127.87 | 14129.81 | 0.47 | 62.31 | 62.37 |
| 08-blender-interior | 28.19 / 62.82 / 95.34 | 0.67 / 28.8 | 90.87 / 99.0 / 100.0 | 38.97 | 1.35 | 103.52 / 111.24 | 80.88 / 86.91 | 127.87 | 14129.81 | 0.3 | 62.31 | 62.37 |
| 09-unity-game | 38.02 / 64.64 / 100.0 | 0.49 / 20.4 | 68.52 / 99.0 / 100.0 | 51.36 | 8.86 | 107.61 / 112.51 | 84.07 / 87.9 | 127.89 | 14097.81 | 0.29 | 62.31 | 62.37 |

### Requests and samples

| Task | Client | Requests / cold | Input / cached / output tokens | Samples | Interval median / max (s) | Exit | Timeout |
|---|---|---|---|---|---|---|---|
| 01-math | pi | 1 / 1 | 1443 / 0 / 32768 | 295 | 1.05 / 1.12 | 1 | False |
| 02-coding | dsh | 136 / 3 | 3592420 / 3391712 / 124108 | 1012 | 1.07 / 1.91 | 0 | False |
| 03-spa-tools | pi | 114 / 1 | 11481492 / 11308768 / 113231 | 1327 | 1.09 / 4.97 | 0 | False |
| 04-complex-web-orchestrated | dsh | 411 / 2 | 40010255 / 39248320 / 319235 | 3077 | 1.08 / 5.8 | 0 | True |
| 05-web-2d-animation | pi | 49 / 1 | 4813380 / 4667616 / 76634 | 902 | 1.08 / 1.66 | 0 | False |
| 06-web-3d-scene | dsh | 78 / 1 | 8514957 / 8336000 / 87868 | 1228 | 1.1 / 6.01 | 0 | False |
| 07-threejs-game | pi | 74 / 1 | 5136419 / 5032928 / 74198 | 886 | 1.07 / 1.2 | 0 | False |
| 08-blender-interior | dsh | 75 / 0 | 5717064 / 5533056 / 95769 | 1180 | 1.08 / 6.71 | 0 | False |
| 09-unity-game | pi | 66 / 1 | 5462029 / 5340288 / 65381 | 1495 | 1.11 / 6.69 | 0 | False |

Closed tasks contain 11402 host samples and 1004 completed requests, plus 0 cancellations and 0 starts without a terminal record in the sampling interval. Detailed TTFT is missing for 0 completions, and Metal peak for 0 samples. Missing values are not imputed. The Metal high-water mark can carry over between tasks. Splash CPU and RSS refer to the HTTP frontend process only, excluding its native child; use Metal allocation rather than this RSS for model residency.

During task 04, a process snapshot at 2026-12-26T01:12:30Z showed concurrent video encoding outside the benchmark process tree. Intervals between nearby host samples were longer. The evidence retains the raw samples and process observation. The snapshot cannot quantify the effect on inference throughput.

During task 06, a process snapshot at 2026-12-26T02:08:31Z captured concurrent video editing and decoding. The snapshot and nearby host samples are included in the evidence bundle.

### Background-request sensitivity

| Model | Excluded | Prefill original / filtered | Decode original / filtered | TTFT original / filtered |
|---|---|---|---|---|
| NemoChonk | 0 | 1,423.36 / 1,423.36 | 55.04 / 55.04 | 2,181.90 / 2,181.90 |
| Glimmer | 0 | 536.46 / 536.46 | 58.50 / 58.50 | 1,700.30 / 1,700.30 |
| Qwen4 | 13 | 2,403.37 / 2,404.56 | 124.18 / 124.18 | 1,098.79 / 1,112.17 |
| Flash Next | 0 | 986.99 / 986.99 | 68.51 / 68.51 | 1,424.07 / 1,424.07 |

The archived Glimmer filter requires explicitly disabled thinking and input/output pairs of 954/2 or 1,278/12 tokens. NemoChonk has 896 records without the thinking flag. No NemoChonk request matches either token signature. This filter covers those two known patterns.

## Independent acceptance

The evidence ZIP includes the acceptance records and scoring criteria for each graded task.

### 01-math · 0/100

Pi exited with code 1 after 308.2 seconds. Splash reached the 32,768 output-token cap while still reasoning. The submitted answer had zero bytes, so all four problems score zero. The wall-clock limit was not reached.

### 02-coding · 100/100

The archived verifier passed all 13 correctness cases and all four scale targets. C++ took 0.423 s / 9.55 MiB, Rust 0.011 s / 2.80 MiB, Python 0.639 s on the 100K repeated-string case and 0.574 s on the random case, and Go 0.039 s / 28.05 MiB. The submitted sources separate the core data structures from their input/output paths.

### 03-spa-tools · 89/100

All 25 supplied tests passed and all three apps fit 390 px with zero captured browser errors. Cron returned 25 annual runs and marked the 1,200-result cap on the seven-day every-minute check. JSONPath and ordinary generation worked, but mixed arrays produced an invalid nested schema type and an incorrectly scoped TypeScript union. The regex app returned one match with global disabled, drew the railroad, and isolated matching in a worker. The shared design reads consistently, although the desktop opening panels push some tools below the first viewport. [Cron](../../assets/2026-12-25-nemochonk-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop-interaction.png) · [JSON Diff](../../assets/2026-12-25-nemochonk-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop-interaction.png) · [Regex](../../assets/2026-12-25-nemochonk-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop-interaction.png)

![Cron Workbench](../../assets/2026-12-25-nemochonk-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop.png)

### 04-complex-web-orchestrated · 93/100

Four verified child sessions inherited NemoChonk. The offline dependency check lacked local package metadata. A separate locked install, TypeScript check, 25 Vitest tests and production build succeeded. The map shows 40 stations, six hubs and live trains. Wheel, drag, zoom and station details worked. Closing Harbor Central–Kuro Library added a map overlay and changed the journey from 29 minutes with zero transfers to 59 minutes with three. The Chinese search, bilingual headings and theme switch worked. Map labels and overlays can crowd the mobile view. The selected endpoints yielded the same baseline itinerary in all three modes; the routing unit suite covers the algorithms separately. [Map](../../assets/2026-12-25-nemochonk-q8-splash/captures/04-complex-web-orchestrated/map-desktop.png) · [Reroute](../../assets/2026-12-25-nemochonk-q8-splash/captures/04-complex-web-orchestrated/planner-reroute.png) · [Operations](../../assets/2026-12-25-nemochonk-q8-splash/captures/04-complex-web-orchestrated/ops-desktop.png) · [Mobile](../../assets/2026-12-25-nemochonk-q8-splash/captures/04-complex-web-orchestrated/map-mobile.png)

![Rail map](../../assets/2026-12-25-nemochonk-q8-splash/captures/04-complex-web-orchestrated/map-desktop.png)

### 05-web-2d-animation · 86/100

Four live captures show the specified weather, the vehicle in motion, and the fully collapsed HUD. The crossing progressed through warning, vehicle crossing, raised gates, pedestrians and calm. The browser reported zero errors and no external resources. Atmospheric layers read clearly, while road reflections are subdued. A 4.51 s sample at 1440×900 CSS pixels and DPR 2 measured 34.1 browser animation callbacks/s. Audio was off during the capture. [Golden](../../assets/2026-12-25-nemochonk-q8-splash/captures/05-web-2d-animation/golden-hour.png) · [Blue](../../assets/2026-12-25-nemochonk-q8-splash/captures/05-web-2d-animation/blue-hour-tram.png) · [Midnight](../../assets/2026-12-25-nemochonk-q8-splash/captures/05-web-2d-animation/midnight.png) · [HUD collapsed](../../assets/2026-12-25-nemochonk-q8-splash/captures/05-web-2d-animation/midnight-hud-collapsed.png)

![Vehicle crossing](../../assets/2026-12-25-nemochonk-q8-splash/captures/05-web-2d-animation/blue-hour-tram.png)

### 06-web-3d-scene · 84/100

All five camera presets rendered distinct frames. The brass armillary, gearing and orbiting bodies read well against the dome. The study, bookshelves and gallery were recognizable, while the lighting and bloom partly flatten the surfaces. Keyboard presets, orbit dragging, HUD suppression and eight hotspot definitions were verified. WebGL2 reported zero errors and no external resources. The supplied stats reported 1,168–1,720 draw calls across the five presets. A 3.09-second browser sample yielded 44.0 animation callbacks per second. [Hero](../../assets/2026-12-25-nemochonk-q8-splash/captures/06-web-3d-scene/preset-1.png) · [Armillary](../../assets/2026-12-25-nemochonk-q8-splash/captures/06-web-3d-scene/preset-2.png) · [Dome](../../assets/2026-12-25-nemochonk-q8-splash/captures/06-web-3d-scene/preset-4.png) · [Study](../../assets/2026-12-25-nemochonk-q8-splash/captures/06-web-3d-scene/preset-5.png)

![Astral library](../../assets/2026-12-25-nemochonk-q8-splash/captures/06-web-3d-scene/preset-1.png)

### 07-threejs-game · 85/100

The game built cleanly and all 11 Vitest tests passed. The live controls advanced score and distance, changed lateral position and height, and spent boost. Pause froze the recorded state, natural collisions ended the run at 356.3 distance units, and restart restored three shields. The tested forward run stayed in the first biome; the source and unit results document streaming, the four obstacle types and near-miss scoring. The title and race presentation are coherent, though low dark hazards can be hard to distinguish against the track. [Title](../../assets/2026-12-25-nemochonk-q8-splash/captures/07-threejs-game/title.png) · [Gameplay](../../assets/2026-12-25-nemochonk-q8-splash/captures/07-threejs-game/gameplay.png) · [Collision](../../assets/2026-12-25-nemochonk-q8-splash/captures/07-threejs-game/game-over.png) In a separate source probe, distance-only scoring was identical at 20, 30, 60 and 120 updates/s. The first 4,096 generated chunks had a horizontal lane on every sampled row, with lasers and arches requiring vertical timing. The sector function returned invalid palette indices at 2,800 and 4,200 distance units, and direct construction of those chunks threw TypeError. This limits the endless loop.

![Canyon racer](../../assets/2026-12-25-nemochonk-q8-splash/captures/07-threejs-game/gameplay.png)

### 08-blender-interior · 90/100

The scene reopened in Blender 5.1.2 with 966 objects, all three named cameras and no external image files. The separate draft reproduced the object, polygon and material counts. The evaluated geometry matched the declared floor and rug contacts. The sunlit wide shot shows crisp shoji shadows and most of the furnishings. It crops part of the sofa, and some highlights clip. The tea view and orthographic plan communicate the layout clearly, with slightly faceted upholstery. [Wide](../../assets/2026-12-25-nemochonk-q8-splash/captures/08-blender-interior/hero_wide.png) · [Tea view](../../assets/2026-12-25-nemochonk-q8-splash/captures/08-blender-interior/tea_closeup.png) · [Plan](../../assets/2026-12-25-nemochonk-q8-splash/captures/08-blender-interior/plan_cutaway.png)

![Blender interior](../../assets/2026-12-25-nemochonk-q8-splash/captures/08-blender-interior/hero_wide.png)

### 09-unity-game · 84/100 under the original rubric · Failed playability

The frozen project rebuilt independently in Unity 6000.6.12f1, produced an arm64 app with zero C# errors, and passed 4 EditMode and 5 PlayMode tests. The model’s earlier PlayMode run passed 2 of 4. The native app stayed on the title screen when Start was clicked, while the keyboard could orbit the camera. The active scene had zero EventSystems. The startup test calls StartGame directly and bypasses the button. Gameplay includes the same 10-point title blocker deduction as Glimmer. A scratch-project test used direct calls to unlock one gate on each stage, collect 4, 4 and 5 shards, and reach Victory. This establishes the internal state transitions. Camera lag, basic geometry and obsolete API warnings affected the remaining assessment. [Title](../../assets/2026-12-25-nemochonk-q8-splash/captures/09-unity-game/title.png) · [After Start](../../assets/2026-12-25-nemochonk-q8-splash/captures/09-unity-game/after-start.png) · [Orbit and Esc](../../assets/2026-12-25-nemochonk-q8-splash/captures/09-unity-game/after-orbit-escape.png)

![Unity title after clicking Start](../../assets/2026-12-25-nemochonk-q8-splash/captures/09-unity-game/after-start.png)

## User playtest notes (2026-12-25)

These are the user's observations on the delivered projects, including their acceptance verdict for Unity.

- **05 Kyoto tram animation.** The vehicle looks like a bus, and the scene has no tram. The road slopes diagonally across the frame, while the vehicle travels horizontally, so its path does not follow the road.
- **06 Celestial clockwork.** The camera preset buttons are unreliable. The camera jumps during transitions and can land in the wrong position.
- **07 Three.js canyon racer.** Of the four model versions the user tried, NemoChonk's felt the most complete. The visuals, obstacles, and gameplay worked most consistently in their playtest. Independent acceptance also recorded a palette index error in later track segments.
- **08 Blender interior.** The detail work felt underdeveloped and the scene looked somewhat rough.
- **09 Unity marble game.** Mouse clicks did not activate the game's buttons, including Start, so the user could not enter the first stage. **A game that cannot be started through normal controls fails playability acceptance and counts as incomplete.** The table retains the historical 84/100 under the original rubric for comparison across the four models.

## Independent reviews

Codex 0.180.0 (GPT-6.3 Astra) and Antigravity 1.6.4 (Gemini 4 Neon High) independently received the same prompts, line-numbered frozen source, and sanitized acceptance facts. The Glimmer weighting gives equal weight to tasks, projects within a task, dimensions, and reviewers. The average covers the eight source-review tasks.

[Codex](../../assets/2026-12-25-nemochonk-q8-splash/review/codex.json) · [Antigravity](../../assets/2026-12-25-nemochonk-q8-splash/review/neon.json) · [CSV](../../assets/2026-12-25-nemochonk-q8-splash/review/project-scores.csv) · [JSON](../../assets/2026-12-25-nemochonk-q8-splash/review/paired-scores.json)

| Model | Codex | Antigravity | Code | Logic | Architecture | Combined |
|---|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B UD-Q8_K_XL | 81.30 | 77.55 | 82.85 | 75.54 | 79.88 | 79.42 |
| Muse Glimmer 1.5 Q8 | 75.29 | 65.88 | 73.04 | 67.02 | 71.69 | 70.58 |
| Qwen4 35B Q8 | 89.44 | 81.98 | 87.11 | 82.34 | 87.67 | 85.71 |
| Qwen3.8 Flash Next UD-IQ4_XS | 90.26 | 85.17 | 88.26 | 85.62 | 89.26 | 87.71 |

### Eight task means

| Task | NemoChonk Codex | NemoChonk Antigravity | NemoChonk paired | Glimmer | Qwen4 | Flash Next |
|---|---|---|---|---|---|---|
| 02 | 92.50 | 91.92 | 92.21 | 90.04 | 89.67 | 93.88 |
| 03 | 81.22 | 79.44 | 80.33 | 69.28 | 80.67 | 87.50 |
| 04 | 78.67 | 80.00 | 79.33 | 72.00 | 85.67 | 88.83 |
| 05 | 78.67 | 73.67 | 76.17 | 63.50 | 85.83 | 76.17 |
| 06 | 81.67 | 71.67 | 76.67 | 71.00 | 92.83 | 88.00 |
| 07 | 78.00 | 77.67 | 77.83 | 71.83 | 79.33 | 91.00 |
| 08 | 87.33 | 74.00 | 80.67 | 62.17 | 91.67 | 84.67 |
| 09 | 72.33 | 72.00 | 72.17 | 64.83 | 80.00 | 91.67 |

### Thirteen projects

| Project | Codex code / logic / architecture | Antigravity code / logic / architecture | Combined |
|---|---|---|---|
| 02-C1 | 91 / 94 / 92 | 88 / 97 / 93 | 92.50 |
| 02-C2 | 92 / 82 / 92 | 87 / 97 / 92 | 90.33 |
| 02-C3 | 90 / 98 / 93 | 86 / 94 / 90 | 91.83 |
| 02-C4 | 91 / 99 / 96 | 88 / 96 / 95 | 94.17 |
| 03-Cron | 86 / 73 / 76 | 82 / 74 / 82 | 78.83 |
| 03-Diff | 85 / 74 / 81 | 82 / 73 / 83 | 79.67 |
| 03-Regex | 87 / 80 / 89 | 80 / 74 / 85 | 82.50 |
| 04 | 84 / 74 / 78 | 85 / 78 / 77 | 79.33 |
| 05 | 83 / 78 / 75 | 77 / 76 / 68 | 76.17 |
| 06 | 86 / 76 / 83 | 79 / 66 / 70 | 76.67 |
| 07 | 82 / 72 / 80 | 79 / 74 / 80 | 77.83 |
| 08 | 89 / 87 / 86 | 76 / 72 / 74 | 80.67 |
| 09 | 82 / 55 / 80 | 78 / 62 / 76 | 72.17 |

## Findings

NemoChonk scored **711 / 900**, including **711 / 800** on the eight code tasks. Glimmer, Qwen4 and Flash Next scored 639, 750 and 734 on code. All four languages passed task 02. NemoChonk’s largest lead over Glimmer was in Blender (+22), and its math answer was empty when output hit the cap.

NemoChonk prefills faster than Glimmer and Flash Next and has the slowest weighted decode and mean TTFT of the four. Task elapsed times include agent calls and tool waits. Peak Metal allocation was **62.37 GiB** and the longest observed input was **208,201 tokens** across the nine tasks.
