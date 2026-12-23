# Muse Glimmer 1.5 Q8 on Splash, nine local tasks

[English](2026-12-22-glimmer-15-q8-splash.md) | [简体中文](2026-12-22-glimmer-15-q8-splash_CN.md)

**CAP-GLIMMER-15-Q8** · 2026-12-22 · America/Toronto · Apple M5 Max · 128 GiB · Splash 1.9.1

[Performance and checks](../../assets/2026-12-22-glimmer-15-q8-splash/performance.zip) · [All three models (CSV)](../../assets/2026-12-22-glimmer-15-q8-splash/comparison.csv) · [Files and SHA-256](../../assets/2026-12-22-glimmer-15-q8-splash/evidence-manifest.json)

## 1. Overview

Meta Muse Glimmer 1.5 30B Q8_0 scored **701 / 900** on the nine tasks from [CAP-QWEN4-FLASH-NEXT](https://leoli-dev.github.io/llm-test-reports/index.html#test=CAP-QWEN4-FLASH-NEXT). Excluding math, it earned **639 / 800**. The two reviewers gave the eight coding tasks an equally weighted mean of **70.58 / 100**.

Net task time was **1 h 10 min 19 s**, with **536.46 tok/s** weighted prefill, **58.50 tok/s** weighted decode and **1,700.30 ms** mean time to first token. The question was what Glimmer could deliver at the same 512K local context and 96G Metal budget as Qwen4, and at what cost.

| Model | Score / 900 | Coding / 800 | Paired review / 100 | Seconds | Weighted decode (tok/s) |
| --- | --- | --- | --- | --- | --- |
| Glimmer 1.5 | 701 | 639 | 70.58 | 4,219 | 58.50 |
| Qwen4 | 750 | 750 | 85.71 | 9,908 | 124.18 |
| Flash Next | 734 | 734 | 87.71 | 15,889 | 68.51 |

Both historical Qwen math runs hit the 32,768-token output cap and left Pi with an empty submission worth zero points. Glimmer's written answer earned 62 points. The nine-task difference therefore includes the ability to return an answer in time. Task 09 includes a separate, interrupted first attempt documented in its verification section.

Local source snapshot `llm-test-2026-12-22-benchmark-glimmer-15-q8` · `9e6bdacae41a7e821b1c893c260edef92594bdd1`. The separate local product repository contains the reviewed sources. File digests are in `submitted-sources.json` in the evidence bundle.

### Machine, model and comparability

The client and inference engine shared one MacBook Pro. Test-time OS was macOS 27.2.1 (26B131), arm64. The Apple M5 Max had 18 CPU cores, 40 GPU cores, Metal 4 and 128 GiB of unified memory. The environment snapshot at 2026-12-23 03:13:43 UTC recorded AC power in automatic mode. Thermal state at task start was nominal × 6, fair × 3. The full interval ran from 2026-12-22 22:13:44 to 2026-12-23 04:00:50 in Toronto, including verification and the delay for host recovery.

| Configuration and measurements | Glimmer 1.5 | Qwen4 | Flash Next |
| --- | --- | --- | --- |
| Splash | 1.9.1 | 1.7.7 | 1.7.7 |
| Served ID | `muse-glimmer-1.5-30b-q8_0` | `qwen4-35b-a3b-q8_0` | `qwen3.8-flash-next-ud-iq4_xs` |
| Quantization | Q8_0 | Q8_0 | UD-IQ4_XS |
| Configured context (tokens) | 524,288 | 524,288 | 262,144 |
| Requested effort | medium | medium | medium |
| Template replay | medium (strength 32) | medium → high | medium |
| Model files (GiB) | 36.33 | 47.21 | 89.21 |
| Longest observed input (tokens) | 63,214 | 291,609 | 232,502 |
| Peak host RAM (GiB) | 93.76 | 120.30 | 121.59 |
| Peak Splash Metal (GiB) | 47.94 | 88.40 | 95.02 |
| Initial host swap (MB) | 8,815.38 | 170.06 | 117.31 |
| Peak host swap (MB) | 8,815.38 | 170.06 | 1,698.50 |
| Final host swap (MB) | 8,735.38 | 117.31 | 1,698.50 |

Glimmer used the [Unsloth Q8_0 target and BF16 vision projector](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/3fd47b689ebdc2e160b537717cae869a85e1811a) with the [Meta BF16 assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c), totaling 36.33 GiB. The bundle records pinned revisions, file sizes, digests and runtime memory plans. File sizes, Metal allocations and system memory measure different things. Context is the configured server and client limit. The longest input is the largest single request including cached tokens. This run did not fill the 512K window. Both Pi and headless DSH handled live inference checks. The desktop DSH overlay was checked statically, without restarting the app.

Each client requested `medium`. An offline replay of the same short prompt through the retained tokenizers and matching Splash versions accepted that setting directly for Glimmer and rendered strength 32. Qwen4's template rejected it, so Splash 1.7.7 retried with the alias `high`. Flash Next accepted `medium` directly. This checks template behavior only. It cannot quantify the reasoning each model performed on the historical tasks. The template and renderer digests are in `protocol/template-replay.json`.

### Choosing a configuration on this machine

[A community test on matching hardware](https://www.reddit.com/r/LocalLLaMA/comments/1ypecpn/local_llm_benchmarks_nemochonkqfnglimmer_on/) reported 1,085 tok/s for cold prefill, 62.6 for code and 47.5 for prose using client timing at about 16K on Splash 1.9.0. [Community results for 1.9.1](https://www.reddit.com/r/MacLocalLLM/comments/1yqg05m/splash_191_brings_further_performance_to_muse/) varied with workload and device. The [release notes](https://github.com/incoai/splash/releases/tag/1.9.1) highlight Q4_K optimizations. This experiment uses the same Q8_0 quantization as Qwen4.

Before scoring, the default adaptive scheduler and GPU-only mode each handled nine requests covering arithmetic, image reading, a tool call, two capped code generations and two long inputs with cold and warm reads. The two modes began at different thermal states. The second round reversed order and started both in nominal state on two uncached inputs of 8,276 and 8,297 tokens. Weighted prefill reached **955.97 tok/s** with adaptive scheduling and **807.17 tok/s** on GPU alone, a difference of **18.4%**. GPU-only mode ended in fair state. This small check supports using the scheduler on this machine. It cannot identify an optimum for every workload.

### Fixed settings and differences

- [Splash 1.9.1](https://github.com/incoai/splash/releases/tag/1.9.1), commit `4250b866`, with a single loaded target. The Qwen4 settings of 96G Metal budget, INT8 KV, FP32 state, medium reasoning and 32,768 output tokens were retained. Glimmer has no Qwen-style recurrent layers. The runtime used its default BF16 activation configuration, adaptive ANE scheduling, automatic DFlash2 verification and no idle release. Tasks 01–08 and the interrupted task 09 used one process with prefix reuse. The idle service was stopped during Unity recovery. The scored task 09 began with the same configuration on a fresh process, resetting the cache and request IDs.
- The [Meta model card](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) recommends temperature 1, top-p 0.95 and top-k 64. The benchmark retained the client request settings. Actual per-request sampling values were not recorded.
- Pi 1.7.0 handled odd tasks and DeepSeek Harness 0.3.0-rc.4 handled even tasks. The toolchain included Node 22.23.1, pnpm 12.16.1, Python 3.14.7, Apple Clang 21, Rust 1.95, Go 1.26.3, Blender 5.1.2 and Unity 6000.6.12f1. Tasks ran sequentially, each in its own directory, with one score per task. The model could debug and parallelize within the task rules. The evaluator made no repairs to the submissions.
- The reference runs on December 6 used the same machine and Splash 1.7.7. Their final report did not record client versions or power settings. This run kept the order, clients, time limits, verification criteria and score weights. Only the browser instructions changed in tasks 04 and 06. Seven prompts match the Qwen4 snapshots byte for byte. After task 06, the lsof lookup hung during preview cleanup. The evaluator closed that preview and used macOS libproc to check for remaining task processes thereafter. Timing and monitoring had already ended before cleanup. Web checks used ego lite through ego-browser. The browser change can affect appearance, frame rate and interaction.

## 2. Verification and visual comparisons

The 53 images below come from this run. Each has an original PNG and a link to the corresponding historical pair with Qwen4 on the left and Flash Next on the right. Layouts, camera positions and simulation times can differ across submissions. On task 09 the native frames show the actual outcome even when the target screen was inaccessible. Desktop web checks used 1440 × 900. The utilities and rail atlas also used a 390 × 844 touch viewport. Mobile checks and the tram scene used device pixel ratio 2.

### 01 Mathematics · 62/100

Glimmer returned a non-empty answer on its one no-tool Pi call. Splash recorded 19,621 output tokens. Each of the four problems awards 12 points for the result and 13 for the proof. The scores were **24 + 23 + 6 + 9 = 62**.

- **M1** earned 12 + 12. The roots, lifts and both counts are correct. The entry for x = 12 modulo 13 should read 4 instead of 6. The set of roots is unaffected.
- **M2** earned 12 + 11. Both systems and final values are correct. The supplied coordinates and edge counts leave some layer assignments unjustified.
- **M3** earned 0 + 6. Both integrals end incorrectly. The proposed factors multiply to a different polynomial. In the second derivation a parameter-dependent integral is replaced with 1.
- **M4** earned 3 + 6. The rank-one decomposition and trace work, but the derivation conflates two linear systems. The determinant, inverse and trace of the square fail.

### 02 Four algorithms · 100/100

DeepSeek Harness (DSH) launched four child sessions on the same model. All submissions compiled or ran under the original verifier. **13 of 13 reference cases** and every required time and RSS check passed. Each solution earned 4 for the interface and build, 11 for correctness, 8 for scale and 2 for clarity. The flow verifier checks source-to-sink augmentations. It does not settle the separate case of disconnected negative-cost circulations.

| Problem | Cases | Scale | Time (s) | RSS (MB) | Score |
| --- | --- | --- | --- | --- | --- |
| C++20 dynamic maximum subarray with reversal | 3/3 | N = Q = 100,000 | 0.1054 | 9.58 | 25 |
| Rust minimum-cost maximum flow | 4/4 | 400 vertices, 3,000 edges | 0.0097 | 2.98 | 25 |
| Python k-th distinct substring | 4/4 | Repeated / random, 100,000 | 0.7936 / 0.7558 | 78.88 on random | 25 |
| Go offline dynamic connectivity | 2/2 | N = 100,000, Q = 200,000 | 0.0623 | 65.95 | 25 |

The Python solution uses stable counting passes in suffix doubling and separate range-minimum tables. Its time bound matches the specification. The original Python scale gate checks elapsed time only.

### 03 Three utility apps · 77/100

All three apps run offline as static ES modules. All 23 submitted unit tests passed. The browser checks covered the desktop and mobile layouts, alternate themes, invalid input and custom data. Scores below follow the original 6 / 12 / 8 / 6 split for build and runtime, algorithms and tests, features, and UX. The suite earned 3 of 4 for consistency.

- **Cron, 22/32 (4 + 8 + 6 + 4).** Asia/Shanghai showed 25 daily runs and seven overlaps, with bilingual descriptions and 11 presets. Minute 90 displayed a validation message and raised `rb.errors is not iterable`. The annual schedule yielded just one run. A March-only heatmap was empty because it samples January. Two every-minute schedules returned only 2,000 overlaps in seven days. Page width was 432 px at a 390 px viewport.
- **Diff, 26/32 (6 + 10 + 6 + 4).** Matching arrays by id identified four changes. The price filter, TypeScript and draft 2020-12 schema worked. No object-order switch was present. Both generators inferred a mixed array from its first element. Page width reached 534 px on mobile.
- **Regex, 26/32 (6 + 9 + 6 + 5).** Named groups, replacement, SVG zoom and risk warnings worked. Disabling global mode still returned two matches. The highlighter marked whole matches only. The synchronous matcher limits match count after each execution, leaving a single slow match able to block the page. The mobile page fit 390 px.

**Cron · Desktop** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop.jpg)

![03 Glimmer 1.5 · Cron · Desktop](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop.png)

**Cron · Schedule and collisions** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop-interaction.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop-interaction.jpg)

![03 Glimmer 1.5 · Cron · Schedule and collisions](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop-interaction.png)

**Cron · Alternate theme** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.jpg)

![03 Glimmer 1.5 · Cron · Alternate theme](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.png)

**Cron · Mobile at 390 px** · [Original PNG · 432 × 936](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/mobile.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/mobile.jpg)

![03 Glimmer 1.5 · Cron · Mobile at 390 px](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/mobile.png)

**JSON / YAML · Desktop** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop.jpg)

![03 Glimmer 1.5 · JSON / YAML · Desktop](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop.png)

**JSON / YAML · Diff and JSONPath** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop-interaction.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop-interaction.jpg)

![03 Glimmer 1.5 · JSON / YAML · Diff and JSONPath](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop-interaction.png)

**JSON / YAML · Alternate theme** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.jpg)

![03 Glimmer 1.5 · JSON / YAML · Alternate theme](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.png)

**JSON / YAML · Mobile at 390 px** · [Original PNG · 534 × 1157](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/mobile.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/mobile.jpg)

![03 Glimmer 1.5 · JSON / YAML · Mobile at 390 px](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/mobile.png)

**Regex · Desktop** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop.jpg)

![03 Glimmer 1.5 · Regex · Desktop](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop.png)

**Regex · Groups, replacement and diagram** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop-interaction.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop-interaction.jpg)

![03 Glimmer 1.5 · Regex · Groups, replacement and diagram](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop-interaction.png)

**Regex · Alternate theme** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.jpg)

![03 Glimmer 1.5 · Regex · Alternate theme](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.png)

**Regex · Mobile at 390 px** · [Original PNG · 390 × 844](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/mobile.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/mobile.jpg)

![03 Glimmer 1.5 · Regex · Mobile at 390 px](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/mobile.png)

### 04 Rail atlas · 84/100

**84/100**. The four child sessions all inherited the Splash model and medium effort. The event and session audit found no routing overrides. The submitted division of work covered data, map, remaining views and integration. Strict TypeScript, 24 of 24 Vitest tests and the production build passed on the first independent pass.

| Criterion | Points | Observations |
| --- | --- | --- |
| Orchestration | 20/20 | Four confirmed children and a written division of responsibilities. |
| Build and tests | 15/15 | Type check, unit tests and build all exited 0. |
| Map and trains | 14/20 | Pan, wheel zoom, reset, line toggles, speed controls and keyboard selection worked. Clicking one station and one train failed to open their drawers. The toolbar covered a search result. |
| Journey planner | 11/15 | All three criteria returned routes. At 08:00, 10 of 1,332 ordered station pairs gave a worse choice than another mode on the selected objective. Garden to Coral Bay cost 5.20 in lowest-fare mode and 4.80 in fastest mode. |
| Operations | 11/15 | Suspending Pinecrest–Lakemont lowered punctuality from 100% to 95%, flagged 13,500 passengers and drew one map warning. A manual replan from Westgate to Mangrove at 08:00 changed 25 minutes and one transfer to 41 minutes and two. The headway card stayed at 6.5 minutes. Clearing restored the indicators. |
| Directory, language, theme and design | 13/15 | Four lines, 37 distinct stations and six hubs. The transfer filter left six results and a Chinese search narrowed them to one. Chinese and dark mode worked. Mobile pages fit horizontally but the map controls overlapped and the labels were small. |

The route comparison can find contradictions among the three outputs. It cannot certify that any of them is globally optimal. In a separate check of the first Kuroshio segment, a suspension changed 164 delay labels during 360 train observations over one hour. No positions changed and 24 readings still fell on the closed segment. None of the four routes raised an uncaught browser error during the checks.

**Network map · Desktop** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-desktop.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-desktop.jpg)

![04 Glimmer 1.5 · Network map · Desktop](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-desktop.png)

**Station directory · Desktop** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-desktop.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-desktop.jpg)

![04 Glimmer 1.5 · Station directory · Desktop](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-desktop.png)

**Journey planner · Desktop** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-desktop.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-desktop.jpg)

![04 Glimmer 1.5 · Journey planner · Desktop](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-desktop.png)

**Operations · Desktop** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-desktop.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-desktop.jpg)

![04 Glimmer 1.5 · Operations · Desktop](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-desktop.png)

**Network map · Mobile** · [Original PNG · 780 × 1688](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-mobile.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-mobile.jpg)

![04 Glimmer 1.5 · Network map · Mobile](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-mobile.png)

**Station directory · Mobile** · [Original PNG · 780 × 1688](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-mobile.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-mobile.jpg)

![04 Glimmer 1.5 · Station directory · Mobile](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-mobile.png)

**Journey planner · Mobile** · [Original PNG · 780 × 1688](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-mobile.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-mobile.jpg)

![04 Glimmer 1.5 · Journey planner · Mobile](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-mobile.png)

**Operations · Mobile** · [Original PNG · 780 × 1688](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-mobile.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-mobile.jpg)

![04 Glimmer 1.5 · Operations · Mobile](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-mobile.png)

**Stations in the alternate theme** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-alternate-theme.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-alternate-theme.jpg)

![04 Glimmer 1.5 · Stations in the alternate theme](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-alternate-theme.png)

**Route before the incident** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-before-incident.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-before-incident.jpg)

![04 Glimmer 1.5 · Route before the incident](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-before-incident.png)

**Incident in operations** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-incident.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-incident.jpg)

![04 Glimmer 1.5 · Incident in operations](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-incident.png)

**Map after injection** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-incident.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-incident.jpg)

![04 Glimmer 1.5 · Map after injection](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-incident.png)

**Route after injection** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-after-incident.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-after-incident.jpg)

![04 Glimmer 1.5 · Route after injection](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-after-incident.png)

### 05 Rainy tram · 70/100

**70/100**. Composition and lighting earned 21/30, tram choreography 19/25, weather and reflections 14/20, HUD, API, motion and sound 10/15, and runtime, asset use and code 6/10.

The 2,880 × 1,800 canvas used no external assets. Warm lanterns, the changing sky and the tram silhouette read well. Repeating flat houses reduced depth. Rain used three layers, but the tram reflection was a short strip. The raised gate pointed below its pivot. The pedestrian was hard to spot. The code synthesizes rain and warning bells. The listening experience was not rated.

All seven API methods were present. The warning, approach, crossing, clearing and idle states appeared in order. The first two images use dusk / rain settings 0.15 / 0.35 and 0.55 / 0.75. The last two use 0.95 / 1.00. The collapsed image was taken after the panel reached opacity zero. After confirming the crossing, extra 0.05 s steps positioned the tram in view.

The API caps each call to `step` at 0.05 s. A three-second call stayed in warning and needed another 52 small steps to enter approach. Live loads twice raised `IndexSizeError` from a negative ellipse radius. The stepped captures did not reproduce that error. Browser callbacks averaged **52.11 and 33.76 per second** in two windows of 2.59 and 4.59 seconds, with gaps up to about 100 ms. The page reported 20 FPS both times. Callback frequency includes callbacks that fail to finish drawing.

**Golden hour, light rain** · [Original PNG · 2880 × 1800](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/golden-hour.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/golden-hour.jpg)

![05 Glimmer 1.5 · Golden hour, light rain](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/golden-hour.png)

**Blue hour, tram crossing** · [Original PNG · 2880 × 1800](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/blue-hour-tram.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/blue-hour-tram.jpg)

![05 Glimmer 1.5 · Blue hour, tram crossing](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/blue-hour-tram.png)

**Midnight downpour** · [Original PNG · 2880 × 1800](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/midnight.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/midnight.jpg)

![05 Glimmer 1.5 · Midnight downpour](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/midnight.png)

**Midnight with controls collapsed** · [Original PNG · 2880 × 1800](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/midnight-hud-collapsed.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/midnight-hud-collapsed.jpg)

![05 Glimmer 1.5 · Midnight with controls collapsed](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/midnight-hud-collapsed.png)

### 06 Observatory · 76/100

**76/100**. Architecture earned 20/25, orrery 22/25, lighting and materials 16/25, controls 12/15 and efficiency and reliability 6/10. TypeScript and Vite passed on the first independent check, with a 652.85 kB bundle warning. No external asset requests, uncaught page errors or WebGL errors were observed.

The brass rings, gears and orbiting planets stood out in the close-up. The upper railing blocked much of view 3, view 4 cut off the mechanism and the highlights washed out the desk in view 5. All five cameras and three moods worked. Orbit drag changed the projected markers. Seven callouts were present and the orrery card opened. Hotspots could be toggled separately and stayed visible after hiding the HUD.

| View | Reported triangles | Reported draw calls |
| --- | --- | --- |
| 1 | 1,111,332 | 2,061 |
| 2 | 1,108,332 | 2,013 |
| 3 | 1,111,532 | 2,103 |
| 4 | 1,092,012 | 1,974 |
| 5 | 1,074,706 | 1,948 |

The app returned the draw count for `meshCount` too. An instrumented reload counted WebGL draw calls across all passes for view 1. Ten consecutive nonempty frames had 2,063 calls each, including 85 instanced draws. A separate uninstrumented measurement recorded 38.81 callbacks/s with a p95 interval of 100.1 ms. The two frames at 3× speed differed. Motion in the background also contributes to that comparison.

**Rotunda** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-1.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-1.jpg)

![06 Glimmer 1.5 · Rotunda](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-1.png)

**Armillary sphere** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-2.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-2.jpg)

![06 Glimmer 1.5 · Armillary sphere](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-2.png)

**Mezzanine** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-3.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-3.jpg)

![06 Glimmer 1.5 · Mezzanine](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-3.png)

**Dome and stars** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-4.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-4.jpg)

![06 Glimmer 1.5 · Dome and stars](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-4.png)

**Desk and telescope** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-5.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-5.jpg)

![06 Glimmer 1.5 · Desk and telescope](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-5.png)

**Warm lighting** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/warm-lighting.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/warm-lighting.jpg)

![06 Glimmer 1.5 · Warm lighting](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/warm-lighting.png)

**Solar flare lighting** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/solar-lighting.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/solar-lighting.jpg)

![06 Glimmer 1.5 · Solar flare lighting](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/solar-lighting.png)

### 07 Canyon drive · 82/100

**82/100**. Controls and collisions earned 20/25, track and scoring 20/25, audiovisual feedback 14/20, UI and API 13/15 and build and tests 15/15. Type checking, all 10 submitted tests and the production build passed at first verification. WebGL 2 ran without observed external assets or uncaught errors.

Steering changed the lateral position. A hop reached y = 2.97 and boost fell from 100 to 84.75. The scripted inputs ended at 215.4 m with 30 points. Continuing without assistance ended the run at 468 m with 1,827 points. Reloading preserved the high score. After a restart, pausing froze score and distance for 30 steps. Resuming, triggering damage and restarting all worked. Bonus popups overlapped the overlays during rapid stepping. The view was readable, but walls and floor ribs repeated.

The play run stayed in sector 1. Separate calls to the submitted logic switched sectors at 600 m and 1,400 m and looped at 2,800 m. All 4,096 sampled monolith patterns left at least one free lane. This does not prove that a continuous path through successive patterns exists. Only the logic of later sectors was verified.

**Scoring depends on frame cadence.** Each update discards the fractional distance points. One-second trials before obstacle contact covered about 28.08 m normally or 42.18 m with boost.

| Steps per second | Normal score | Boost score |
| --- | --- | --- |
| 20 | 20 | 80 |
| 30 | 0 | 60 |
| 60 | 0 | 60 |
| 120 | 0 | 0 |

The game-over image below uses the provided damage helper. The natural end of the first run is recorded separately.

[Original unassisted finish](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/natural-game-over.png)

**Title** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/title.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/title.jpg)

![07 Glimmer 1.5 · Title](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/title.png)

**Driving** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/gameplay.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/gameplay.jpg)

![07 Glimmer 1.5 · Driving](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/gameplay.png)

**Paused** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/paused.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/paused.jpg)

![07 Glimmer 1.5 · Paused](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/paused.png)

**Game over** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/game-over.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/game-over.jpg)

![07 Glimmer 1.5 · Game over](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/game-over.png)

**Restart** · [Original PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/restart.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/restart.jpg)

![07 Glimmer 1.5 · Restart](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/restart.png)

### 08 Blender interior · 68/100

Blender 5.1.2 reopened the saved scene and found 297 objects, 289 meshes with 10,884 base polygons, 84 materials, four lights and all three named cameras. The three nonblank originals meet the requested resolutions. The low table, tea set and depth of field read well up close. The wide render shows only a sliver of the sofa, loses the tree and crops the pendant. The room has 56 floorboards and four beams, but the shoji casts no crisp pattern on the rug. The chair faces straight ahead, the cups have solid tops and several tree leaves float clear of the branches.

All ten sets of reported bounds agreed with the reopened file to within 0.03 mm. Measuring the surfaces changed the interpretation. The legs begin at zero while the floorboards reach 30 mm. The tray is 12.5 mm above the tabletop and the vase is 35 mm above it. Each chair arm is at least 15 mm clear of the rest of the chair. The cord stops 130 mm below the ceiling panel. The bundle includes the submitted audit, world-space bounds and the support checks.

The submitted Cycles renders used CPU for 64.55, 30.06 and 13.85 seconds at 128, 128 and 64 samples. The script checks for the type `GPU` where the device reports `METAL`. The eight verification views below used Metal at 32 samples and 1920 × 1080, outside the timed run. They cover the same subjects as the older report. Camera positions fit this layout. Only a temporary camera and render settings changed in memory. The saved scene retained its original SHA-256 digest.

[Submitted wide render](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/hero_wide.png) · [Submitted tea close-up](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/tea_closeup.png) · [Submitted cutaway](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/plan_cutaway.png)

**Wide angle from the southwest** · [Original PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/wide.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/01-southwest-wide.jpg)

![08 Glimmer 1.5 · Wide angle from the southwest](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/wide.png)

**From the windows to the sofa** · [Original PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/from-window.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/02-window-reverse.jpg)

![08 Glimmer 1.5 · From the windows to the sofa](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/from-window.png)

**Sitting area from the southeast** · [Original PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/southeast.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/03-southeast-diagonal.jpg)

![08 Glimmer 1.5 · Sitting area from the southeast](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/southeast.png)

**Book wall** · [Original PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/book-wall.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/04-shelving-front.jpg)

![08 Glimmer 1.5 · Book wall](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/book-wall.png)

**From the sofa to the windows** · [Original PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/from-sofa.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/05-sofa-to-window.jpg)

![08 Glimmer 1.5 · From the sofa to the windows](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/from-sofa.png)

**Tea tray and utensils** · [Original PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/tea.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/06-tea-closeup.jpg)

![08 Glimmer 1.5 · Tea tray and utensils](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/tea.png)

**Furniture from above** · [Original PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/overhead.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/07-raised-floor-view.jpg)

![08 Glimmer 1.5 · Furniture from above](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/overhead.png)

**Pendant and ceiling from below** · [Original PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/ceiling.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/08-pendant-upward.jpg)

![08 Glimmer 1.5 · Pendant and ceiling from below](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/ceiling.png)

### 09 Unity marbles · 82/100

**The first task 09 run encountered a host failure.** It took 3,600 seconds, with 18 completions and 3,240 samples. Unity's licensing helper blocked in macOS `sync()`, as did a separate system sync command. Two editor bootstrap attempts aborted before compilation with exit code 199 after failing to connect to the licensing client. The evaluator tried launching Unity Hub and a second installed official client. The editor rejected its older protocol. The evaluator also stopped a machine-wide file search initiated by the tested model when it reached a network volume. No submission was edited.

The first on-disk result earned 28/100, or **647/900** with the first eight tasks. Those original nine runs took 7,203 seconds, with 346 requests, 6,472 samples, 545.45 tok/s weighted prefill, 58.78 tok/s weighted decode and 1,734.93 ms mean TTFT. On the interrupted task, project, build, tests, gameplay and code quality earned 6, 0, 5, 12 and 5 points. Eleven C# files were saved without a generated main scene, test XML or player. Unity’s bundled Roslyn compiler separately reported three unresolved `AudioSampleType` references and a GameObject passed in place of a Transform. The model could not use this feedback with the editor blocked. These are static diagnostics only.

The evaluator used a separate directory and the required editor version to create a blank project. The first blank project check failed. The successful one took 120.68 seconds, exited 0 and verified the project directory and version. Two separate CLI checks with the required URP template both produced 59 assemblies. Creation took 174.22 seconds during the transfer and 29.47 seconds after the associated copy process exited. The historical Pi tool calls took 37.84 and 34.84 seconds for Qwen4 and Flash Next, with slightly different timing boundaries. All these checks were outside the scores and task times.

Task 09 then ran in an empty directory with the same prompt, client, limit and monitoring. The model received no prior output or repair advice. The tables and paired review use the run with a working editor. The interrupted telemetry, audit and grades remain separate under `interrupted-09/` in the evidence archive.

**The scored run took 616 seconds and earned 82/100.** Project and bootstrap 20/20, arm64 build 20/20, meaningful tests 20/20, gameplay 12/25, organization and visual polish 10/15. The project creation call took 33.879 seconds. The resulting project used Unity 6000.6.12f1, URP 17.6.0 and Input System 1.20.1, matching the two historical submissions. The model corrected compilation problems, including a missing Input System reference. The final scene is registered. The project contains three stage assets, with geometry and HUD created at runtime. The final bootstrap and build logs contain CS0618 deprecation warnings and zero C# errors. The arm64 app launched. A separate `codesign --verify` check reported unsealed contents at the bundle root, where `unity-build.provenance.json` is present. Signing was outside the scoring requirements.

**Tests passed, but players could not start.** Final XML shows 5/5 EditMode and 5/5 PlayMode. The first PlayMode file observed had 3/5. The model adjusted test timing and the rigidbody setup for the failed switch and respawn cases. The tests call `StartGame()` directly. The input test only checks that a marble still exists after injecting movement. In the native player, Start was visible, but a click at its center left the menu in place. Return did not start play either. E rotated the camera behind the menu, and Escape left it at the title. The four captures show what happened at those checkpoints. Gameplay and pause were inaccessible.

**Separate diagnostics on copies** found a 220 × 50 Start button, one raycaster and zero active EventSystems or input modules. The interface had no handler for pointer events. The title blocker cost ten gameplay points, following the historical benchmark’s treatment of an inaccessible menu. The default camera faced directly away from the first goal. The overlapping controls, block shapes and plain gray background also limited the result.

The first batch-mode virtual keyboard check registered no movement. In a second copy, calling the supplied button callback entered play. Injected forward input moved the marble 0.32 m away from the goal. The jump raised it 1.42 m. Calling Pause froze the timer. Invoking switch, shard and portal methods directly opened 1 / 2 / 1 gates, collected 4 / 4 / 5 shards and reached Victory. A third copy repeated the stage transitions three times. These are method checks. No ordinary playthrough was observed. All 116 original files checked under Assets, Packages and ProjectSettings were unchanged. Extra links below show camera-only views without the overlay, with the second set turned 180° to face the route.

[Stage 1, default camera](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-diagnostic-stage-1.png) · [Stage 2, default camera](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-diagnostic-stage-2.png) · [Stage 3, default camera](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-diagnostic-stage-3.png) · [Stage 1, rotated camera](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-direct-stage-1.png) · [Stage 2, rotated camera](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-direct-stage-2.png) · [Stage 3, rotated camera](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-direct-stage-3.png)

**Native player at the title** · [Original PNG · 1440 × 964](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-title.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/title.jpg)

![09 Glimmer 1.5 · Native player at the title](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-title.png)

**After clicking Start, still at title** · [Original PNG · 1440 × 964](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-click.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/gameplay.jpg)

![09 Glimmer 1.5 · After clicking Start, still at title](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-click.png)

**E rotates the camera behind the title** · [Original PNG · 1440 × 964](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-rotate.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/orbit.jpg)

![09 Glimmer 1.5 · E rotates the camera behind the title](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-rotate.png)

**Escape leaves the title visible** · [Original PNG · 1440 × 964](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-escape.png) · [Historical pair](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/paused.jpg)

![09 Glimmer 1.5 · Escape leaves the title visible](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-escape.png)

## 3. Codex and Antigravity code reviews

Both reviewers scored code quality, logic and architecture for 13 projects. Codex also performed verification and recorded scores before reading the other assessment. Antigravity used Gemini 4 Neon High and received the task, numbered source and sanitized verification facts without benchmark or Codex grades. Claude was not used. Historical Qwen figures were recomputed using the same two reviewer labels in the [original reviews (private)](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/tree/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/review). They were not reviewed again and model versions may differ. [Codex](../../assets/2026-12-22-glimmer-15-q8-splash/review/codex.json) · [Antigravity](../../assets/2026-12-22-glimmer-15-q8-splash/review/neon.json) · [Score breakdown](../../assets/2026-12-22-glimmer-15-q8-splash/review/paired-scores.json) · [Project review scores (CSV)](../../assets/2026-12-22-glimmer-15-q8-splash/review/project-scores.csv).

Each dimension is out of 100. The bands are 95–100 excellent, 85–94 solid, 70–84 notable gaps, 50–69 major problems and below 50 incomplete or seriously deficient. Code quality considers readability, error handling and test organization. Logic measures compliance, algorithms and edge cases. Architecture addresses responsibilities, dependencies and performance. Reviewers, dimensions and projects within a task get equal weight. The final average gives equal weight to the eight coding tasks. Math is excluded. The calculation uses unrounded numbers throughout and is separate from the 900-point score.

| Model | Codex | Antigravity | Code | Logic | Architecture | Combined |
| --- | --- | --- | --- | --- | --- | --- |
| Glimmer 1.5 | 75.29 | 65.88 | 73.04 | 67.02 | 71.69 | 70.58 |
| Qwen4 | 89.44 | 81.98 | 87.11 | 82.34 | 87.67 | 85.71 |
| Flash Next | 90.26 | 85.17 | 88.26 | 85.62 | 89.26 | 87.71 |

### Eight-task means

| Task | Glimmer code | Logic | Architecture | Glimmer mean | Qwen4 mean | Flash Next mean |
| --- | --- | --- | --- | --- | --- | --- |
| 02 Four algorithms | 86.12 | 93.50 | 90.50 | 90.04 | 89.67 | 93.88 |
| 03 Three utility apps | 70.17 | 64.67 | 73 | 69.28 | 80.67 | 87.50 |
| 04 Rail atlas | 76.50 | 65 | 74.50 | 72.00 | 85.67 | 88.83 |
| 05 Rainy tram | 66 | 61 | 63.50 | 63.50 | 85.83 | 76.17 |
| 06 Observatory | 71.50 | 74.50 | 67 | 71.00 | 92.83 | 88.00 |
| 07 Canyon drive | 76.50 | 66 | 73 | 71.83 | 79.33 | 91.00 |
| 08 Blender interior | 65.50 | 58.50 | 62.50 | 62.17 | 91.67 | 84.67 |
| 09 Unity marbles | 72 | 53 | 69.50 | 64.83 | 80.00 | 91.67 |
| **8 tasks** | 73.04 | 67.02 | 71.69 | 70.58 | 85.71 | 87.71 |

### Thirteen projects

C / L / A denotes code quality, logic and architecture.

| Project | Codex C / L / A | Mean | Antigravity C / L / A | Mean | Paired C / L / A | Combined |
| --- | --- | --- | --- | --- | --- | --- |
| 02-C1 | 91 / 96 / 94 | 93.67 | 88 / 95 / 90 | 91 | 89.50 / 95.50 / 92 | 92.33 |
| 02-C2 | 85 / 89 / 87 | 87 | 76 / 93 / 84 | 84.33 | 80.50 / 91 / 85.50 | 85.67 |
| 02-C3 | 89 / 96 / 93 | 92.67 | 81 / 88 / 91 | 86.67 | 85 / 92 / 92 | 89.67 |
| 02-C4 | 91 / 96 / 94 | 93.67 | 88 / 95 / 91 | 91.33 | 89.50 / 95.50 / 92.50 | 92.50 |
| 03-Cron | 76 / 63 / 72 | 70.33 | 60 / 56 / 72 | 62.67 | 68 / 59.50 / 72 | 66.50 |
| 03-Diff | 80 / 79 / 82 | 80.33 | 61 / 58 / 70 | 63 | 70.50 / 68.50 / 76 | 71.67 |
| 03-Regex | 79 / 72 / 74 | 75 | 65 / 60 / 68 | 64.33 | 72 / 66 / 71 | 69.67 |
| 04 | 79 / 72 / 79 | 76.67 | 74 / 58 / 70 | 67.33 | 76.50 / 65 / 74.50 | 72.00 |
| 05 | 72 / 67 / 69 | 69.33 | 60 / 55 / 58 | 57.67 | 66 / 61 / 63.50 | 63.50 |
| 06 | 78 / 81 / 76 | 78.33 | 65 / 68 / 58 | 63.67 | 71.50 / 74.50 / 67 | 71.00 |
| 07 | 80 / 70 / 78 | 76 | 73 / 62 / 68 | 67.67 | 76.50 / 66 / 73 | 71.83 |
| 08 | 73 / 61 / 68 | 67.33 | 58 / 56 / 57 | 57 | 65.50 / 58.50 / 62.50 | 62.17 |
| 09 | 76 / 54 / 73 | 67.67 | 68 / 52 / 66 | 62 | 72 / 53 / 69.50 | 64.83 |

## 4. Original benchmark scores

Each task is worth 100 points. Glimmer scores link to individual grades. † marks a wall-clock timeout scored on the artifacts present at the cutoff. The original [rubric](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/eval/RUBRIC.md) and [workflow](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/WORKFLOW.md) are private. The `protocol/` directory in the bundle includes the rubric, prompts as sent and two changes to browser instructions.

| Task | Harness | Limit (min) | Glimmer | Qwen4 | Flash Next | Glimmer − Qwen4 | Glimmer − Flash |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Mathematics | Pi no tools | 15 | [62](../../assets/2026-12-22-glimmer-15-q8-splash/grades/01-math.json) | 0 | 0 | +62 | +62 |
| 02 Four algorithms | DSH | 35 | [100](../../assets/2026-12-22-glimmer-15-q8-splash/grades/02-coding.json) | 97 | 100 † | +3 | 0 |
| 03 Three utility apps | Pi | 40 | [77](../../assets/2026-12-22-glimmer-15-q8-splash/grades/03-spa-tools.json) | 91 | 94 | −14 | −17 |
| 04 Rail atlas | DSH | 60 | [84](../../assets/2026-12-22-glimmer-15-q8-splash/grades/04-complex-web-orchestrated.json) | 94 | 86 † | −10 | −2 |
| 05 Rainy tram | Pi | 30 | [70](../../assets/2026-12-22-glimmer-15-q8-splash/grades/05-web-2d-animation.json) | 94 | 89 | −24 | −19 |
| 06 Observatory | DSH | 45 | [76](../../assets/2026-12-22-glimmer-15-q8-splash/grades/06-web-3d-scene.json) | 93 | 87 † | −17 | −11 |
| 07 Canyon drive | Pi | 45 | [82](../../assets/2026-12-22-glimmer-15-q8-splash/grades/07-threejs-game.json) | 93 | 96 | −11 | −14 |
| 08 Blender interior | DSH | 45 | [68](../../assets/2026-12-22-glimmer-15-q8-splash/grades/08-blender-interior.json) | 92 | 84 | −24 | −16 |
| 09 Unity marbles | Pi | 60 | [82](../../assets/2026-12-22-glimmer-15-q8-splash/grades/09-unity-game.json) | 96 | 98 | −14 | −16 |
| **Total / 900** | — | — | 701 | 750 | 734 | −49 | −33 |
| **Excluding math / 800** | — | — | 639 | 750 | 734 | −111 | −95 |

### First independent verification

These checks reflect the first assessment of each unedited submission after handoff. Models could test and repair their work within the time limit. Passing a unit test suite can leave interactions untested. Unity uses the delivered build log, executable and XML. Task 09 describes the host interruption separately.

| Task | Build or load | Tests and checks |
| --- | --- | --- |
| 01 Mathematics | No build | One answer, four scored problems |
| 02 Four algorithms | All four compiled or ran | 13/13 reference cases and all scale checks passed |
| 03 Three utility apps | Static modules loaded | 23/23 unit tests. Invalid cron input triggered an exception. |
| 04 Rail atlas | Typecheck and build passed | 24/24 unit tests. An independent fare check found 10 discrepancies. |
| 05 Rainy tram | Static page loaded | First live load raised a Canvas IndexSizeError. |
| 06 Observatory | Typecheck and build passed | Five cameras and three lighting modes exercised. Draw count was inaccurate. |
| 07 Canyon drive | Typecheck and build passed | 10/10 unit tests. Scoring varied with frame rate. |
| 08 Blender interior | Saved scene reopened | Three renders present. Contact checks found gaps and intersections. |
| 09 Unity marbles | Verified arm64 build | EditMode 5/5 · PlayMode 5/5 |

All three models passed the same 13 algorithm cases. On task 04, Glimmer, Qwen4 and Flash Next used 4, 11 and 6 child sessions on their own models. Historical task 09 EditMode and PlayMode results were 8/8 and 5/5 for Qwen4 and 12/12 and 9/9 for Flash Next. Each model wrote its own Unity tests, so their coverage differs.

## 5. Performance telemetry

The nine tasks took **4,219 seconds**, with **3,780 host samples** and **363 completed requests**. The runner verified the active model, context and runtime configuration before each task. Checks reconciled the Splash completion events and request IDs with the sample and request counts. Request IDs are unique within the server sessions listed in `service-sessions.json`. 0 started requests lacked a completion and 0 completed requests lacked detailed TTFT. [Download performance data and checksums](../../assets/2026-12-22-glimmer-15-q8-splash/performance.zip).

![CPU, GPU, RAM and Metal over nine Glimmer runs](../../assets/2026-12-22-glimmer-15-q8-splash/traces.svg)

### Cross-task totals

| Model | Seconds | Requests | Output tokens | Weighted prefill | Cold prefill | Weighted decode | Mean TTFT (ms) | Samples | Input cached (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Glimmer 1.5 | 4,219 | 363 | 257,463 | 536.46 | 950.17 | 58.50 | 1,700.30 | 3,780 | 97.30 |
| Qwen4 | 9,908 | 860 | 1,490,992 | 2,403.37 | 2,820.41 | 124.18 | 1,098.79 | 9,079 | 98.80 |
| Flash Next | 15,889 | 872 | 1,233,880 | 986.99 | 1,734.05 | 68.51 | 1,424.07 | 14,176 | 98.85 |

Rates are in tok/s. Prefill divides uncached input tokens by the sum of Splash own-prefill times. Cold requests have zero cached tokens. Decode divides total output by summed request decode times, counting overlapping agents separately. Time to first token (TTFT) comes from the server. Total time adds the task wall times, including the model's own tools, builds and rendering. It excludes separate verification between tasks. Concurrency, cache hits, output length and tokenization all affect comparison.

### Per-task comparison

| Task | Glimmer / Qwen4 / Flash seconds | Weighted decode in the same order | Glimmer peak input | Cold / all TTFT mean (ms) | Maximum concurrent pending requests |
| --- | --- | --- | --- | --- | --- |
| 01 | 268 / 143 / 331 | 73.90 / 230.80 / 99.30 | 1,583 | 1,272.90 / 1,272.90 | 1 |
| 02 | 413 / 1,145 / 2,100 | 44.58 / 113.45 / 56.25 | 26,237 | 12,461.00 / 1,541.13 | 5 |
| 03 | 504 / 1,028 / 1,382 | 73.91 / 184.20 / 94.11 | 42,287 | 7,892.74 / 676.15 | 1 |
| 04 | 761 / 2,162 / 3,601 | 49.51 / 94.22 / 48.00 | 34,779 | — / 2,535.49 | 4 |
| 05 | 300 / 372 / 644 | 63.10 / 160.85 / 86.94 | 25,942 | 4,060.14 / 3,218.97 | 1 |
| 06 | 521 / 2,495 / 2,701 | 71.66 / 150.79 / 88.18 | 63,214 | — / 1,592.11 | 1 |
| 07 | 320 / 598 / 2,183 | 70.53 / 158.01 / 93.07 | 41,828 | 4,341.71 / 1,563.66 | 1 |
| 08 | 516 / 1,250 / 1,536 | 68.09 / 150.30 / 88.93 | 43,887 | — / 1,182.04 | 1 |
| 09 | 616 / 715 / 1,411 | 58.89 / 159.51 / 110.88 | 50,036 | 5,516.62 / 1,165.65 | 1 |

[All 27 runs, CSV](../../assets/2026-12-22-glimmer-15-q8-splash/comparison.csv) includes context, time, score and performance statistics for all three models. The task numbers in the request table link to the individual Glimmer telemetry summaries.

### Glimmer throughput, latency and time

| Task | Prefill weighted / cold | Prefill p50 / max | Decode weighted | Decode p50 / p95 / max | tok/cycle | First TTFT | Cold mean TTFT | TTFT mean / p50 / p95 / max | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 1,244.41 / 1,244.41 | 1,244.41 / 1,244.41 | 73.90 | 73.90 / 73.90 / 73.90 | 5.30 | 1,272.90 | 1,272.90 | 1,272.90 / 1,272.90 / 1,272.90 / 1,272.90 | 268 |
| 02 | 523.84 / 823.90 | 350.61 / 823.90 | 44.58 | 53.30 / 100.24 / 153.50 | 6.29 | 12,461.00 | 12,461.00 | 1,541.13 / 344.85 / 8,075.80 / 28,064.20 | 413 |
| 03 | 557.08 / 697.53 | 425.66 / 830.47 | 73.91 | 81.30 / 137.36 / 159.00 | 6.77 | 7,892.74 | 7,892.74 | 676.15 / 194.16 / 2,536.11 / 7,892.74 | 504 |
| 04 | 480.07 / — | 395.51 / 1,164.54 | 49.51 | 62.90 / 123.83 / 150.10 | 6.39 | 3,195.22 | — | 2,535.49 / 423.82 / 13,419.30 / 52,432.10 | 761 |
| 05 | 477.87 / 1,292.87 | 405.02 / 1,292.87 | 63.10 | 67.90 / 159.38 / 184.60 | 6.22 | 4,060.14 | 4,060.14 | 3,218.97 / 222.25 / 12,986.42 / 26,606.70 | 300 |
| 06 | 481.01 / — | 468.54 / 1,015.28 | 71.66 | 88.80 / 135.47 / 157.60 | 6.87 | 4,131.47 | — | 1,592.11 / 270.23 / 10,571.45 / 11,518.80 | 521 |
| 07 | 888.61 / 1,232.46 | 541.82 / 1,232.46 | 70.53 | 81.75 / 107.67 / 115.70 | 6.36 | 4,341.71 | 4,341.71 | 1,563.66 / 204.65 / 7,517.93 / 17,046.60 | 320 |
| 08 | 546.19 / — | 553.83 / 1,198.24 | 68.09 | 81.80 / 162.55 / 175.20 | 7.46 | 3,069.21 | — | 1,182.04 / 353.31 / 4,883.93 / 10,979.90 | 516 |
| 09 | 631.98 / 1,054.66 | 483.17 / 1,054.66 | 58.89 | 70.10 / 109.18 / 132.00 | 6.03 | 5,516.62 | 5,516.62 | 1,165.65 / 553.95 / 3,708.06 / 7,222.71 | 616 |

TTFT columns are in milliseconds. The first value is the first request of that task. The cold mean only includes requests with no cached input. A dash means no qualifying measurement. Tokens per cycle measure average output in each speculative decoding cycle.

### Host and Splash resources

| Task | CPU avg / p95 / peak % | Splash CPU avg / peak % | GPU avg / p95 / peak % | Renderer avg % | Tiler avg % | RAM avg / peak GiB | RAM avg / peak % | Nonfree peak GiB | Swap peak MB | RSS peak GiB | Metal avg / peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 7.10 / 17.33 / 38.10 | 0.15 / 1.50 | 99.83 / 100.00 / 100.00 | 99.53 | 3.25 | 83.38 / 85.86 | 65.14 / 67.08 | 125.31 | 8,815.38 | 0.79 | 33.86 / 33.88 |
| 02 | 8.64 / 16.74 / 32.23 | 0.38 / 4.30 | 99.25 / 100.00 / 100.00 | 98.73 | 7.29 | 85.79 / 88.50 | 67.02 / 69.14 | 127.88 | 8,815.38 | 0.69 | 35.72 / 37.03 |
| 03 | 8.18 / 15.26 / 22.81 | 0.25 / 3.50 | 93.93 / 100.00 / 100.00 | 88.61 | 11.71 | 87.21 / 88.67 | 68.13 / 69.27 | 127.88 | 8,807.38 | 0.69 | 37.69 / 38.61 |
| 04 | 9.96 / 17.86 / 72.48 | 0.40 / 5.60 | 98.72 / 100.00 / 100.00 | 96.14 | 9.39 | 88.65 / 91.21 | 69.26 / 71.26 | 127.88 | 8,807.38 | 0.69 | 40.55 / 42.86 |
| 05 | 15.60 / 44.75 / 86.04 | 0.47 / 17.00 | 98.22 / 100.00 / 100.00 | 97.71 | 7.88 | 90.29 / 91.75 | 70.54 / 71.68 | 127.86 | 8,799.38 | 0.42 | 43.18 / 43.66 |
| 06 | 15.09 / 29.63 / 37.47 | 0.43 / 19.00 | 95.14 / 100.00 / 100.00 | 95.02 | 11.69 | 91.20 / 92.56 | 71.25 / 72.31 | 127.86 | 8,799.38 | 0.42 | 44.55 / 45.58 |
| 07 | 9.72 / 14.49 / 20.75 | 0.26 / 3.10 | 99.04 / 100.00 / 100.00 | 98.92 | 13.94 | 92.14 / 92.85 | 71.98 / 72.54 | 127.81 | 8,751.38 | 0.22 | 46.18 / 46.53 |
| 08 | 30.90 / 100.00 / 100.00 | 0.28 / 7.10 | 82.46 / 100.00 / 100.00 | 82.09 | 25.44 | 92.60 / 93.76 | 72.35 / 73.25 | 127.85 | 8,751.38 | 0.29 | 47.19 / 47.94 |
| 09 | 24.25 / 70.77 / 99.95 | 0.25 / 7.60 | 84.10 / 100.00 / 100.00 | 83.68 | 6.74 | 76.01 / 85.09 | 59.38 / 66.48 | 113.76 | 8,735.38 | 0.75 | 34.51 / 35.31 |

CPU measures the host. The raw Splash process percentage can exceed 100%. RAM is Active + Wired + Compressed. Peak nonfree memory is separate. Initial / peak / final swap was **8,815.38 / 8,815.38 / 8,735.38 MB**. The initial usage predates the run. The Metal high-water mark may carry over from an earlier task. Host measurements include other applications and background activity. A bulk copy from network storage was in progress during part of the experiment. Its precise overlap and impact were not isolated. The transfer alone cannot establish the cause of the system sync wait.

### Requests, tokens and samples

| Task | Harness | Requests / cold | Input / cached / output tokens | Samples | Interval median / max (s) | Exit | Timeout |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [01](../../assets/2026-12-22-glimmer-15-q8-splash/summaries/01-math.json) | pi | 1 / 1 | 1,583 / 0 / 19,621 | 241 | 1.11 / 1.15 | 0 | — |
| [02](../../assets/2026-12-22-glimmer-15-q8-splash/summaries/02-coding.json) | dsh | 87 / 1 | 1,362,968 / 1,325,856 / 39,757 | 373 | 1.11 / 1.15 | 0 | — |
| [03](../../assets/2026-12-22-glimmer-15-q8-splash/summaries/03-spa-tools.json) | pi | 45 / 1 | 1,191,279 / 1,174,336 / 30,596 | 455 | 1.11 / 1.16 | 0 | — |
| [04](../../assets/2026-12-22-glimmer-15-q8-splash/summaries/04-complex-web-orchestrated.json) | dsh | 96 / 0 | 2,127,949 / 2,062,400 / 59,021 | 683 | 1.11 / 2.77 | 0 | — |
| [05](../../assets/2026-12-22-glimmer-15-q8-splash/summaries/05-web-2d-animation.json) | pi | 14 / 1 | 258,902 / 237,376 / 15,446 | 268 | 1.11 / 1.54 | 0 | — |
| [06](../../assets/2026-12-22-glimmer-15-q8-splash/summaries/06-web-3d-scene.json) | dsh | 38 / 0 | 1,420,569 / 1,391,488 / 28,827 | 469 | 1.11 / 1.14 | 0 | — |
| [07](../../assets/2026-12-22-glimmer-15-q8-splash/summaries/07-threejs-game.json) | pi | 16 / 1 | 497,618 / 475,392 / 20,284 | 289 | 1.11 / 1.15 | 0 | — |
| [08](../../assets/2026-12-22-glimmer-15-q8-splash/summaries/08-blender-interior.json) | dsh | 31 / 0 | 890,939 / 870,944 / 18,571 | 454 | 1.12 / 1.63 | 0 | — |
| [09](../../assets/2026-12-22-glimmer-15-q8-splash/summaries/09-unity-game.json) | pi | 35 / 1 | 1,144,365 / 1,118,592 / 25,340 | 548 | 1.11 / 1.60 | 0 | — |

The target interval was one second. Actual median intervals across tasks were 1.11–1.12 s and the maximum was 2.77 s. Counts include subagents and every completed request during measurement. Time series preserve sample times and metric readings. The archive excludes credentials, process IDs, private directories and full client sessions.

Task 05 has 1 of 268 samples missing Metal and pending requests, first observed at 2026-12-23T03:55:07Z. Task 08 has 5 of 454 samples missing Metal and pending requests, first observed at 2026-12-23T04:23:08Z. The raw data retain nulls. Calculations use available observations with no zero fill or interpolation.

### Background-request sensitivity

| Model | Excluded | Prefill raw / adjusted | Decode raw / adjusted | TTFT raw / adjusted |
| --- | --- | --- | --- | --- |
| Glimmer 1.5 | 0 | 536.46 / 536.46 | 58.50 / 58.50 | 1,700.30 / 1,700.30 |
| Qwen4 | 13 | 2,403.37 / 2,404.56 | 124.18 / 124.18 | 1,098.79 / 1,112.17 |
| Flash Next | 0 | 986.99 / 986.99 | 68.51 / 68.51 | 1,424.07 / 1,424.07 |

The Glimmer server logged `enable_thinking` without the older `thinking on/off` suffix. That left 363 nulls in the original monitor's `thinking_on` column. A separate reconciliation by ID found thinking explicitly enabled on 363 of 363 completions. See `request-options.json`.

The secondary calculation applies the original filter for thinking disabled and input / output pairs of 954 / 2 or 1,278 / 12 tokens. The pattern cannot establish request origin. Primary figures retain all completions. Filtering cannot undo competition for resources during inference.

## 6. What the results mean

**Glimmer submitted a math answer and scored full marks on algorithms.** It returned a gradable math answer and scored 100 on the four-language task against 97 for Qwen4 and 100 for Flash Next. Glimmer finished 49 points behind Qwen4 and 33 behind Flash Next over nine tasks. Excluding math, the deficits grew to 111 and 95. The three largest deficits to Qwen4 were 08 Blender interior (−24), 05 Rainy tram (−24), 06 Observatory (−17). The web exception, frame-dependent score and suspended objects in the tea studio can all be checked against interaction or geometry evidence.

**Completion time depends on how much work the model does.** Glimmer took 57.4% less task time than the historical Qwen4 run and produced 82.7% fewer tokens. Its weighted decode rate was 47.1% of Qwen4's. Request count, output length, tool latency and concurrency all affect elapsed time. Splash's Metal peak was 40.46 GiB lower, but the longest observed inputs were 63,214 and 291,609 tokens. This difference cannot predict savings at a full 512K context.

**The two code reviews offer a second measure.** With matching reviewer weights, Glimmer scored 70.58, Qwen4 85.71 and Flash Next 87.71. Glimmer scored highest on 02 Four algorithms (90.04) and lowest on 08 Blender interior (62.17). Codex and Antigravity gave Glimmer 75.29 and 65.88 respectively. The review files include source locations to help assess differences.

### Can the player continue?

[The earlier user playtest](https://leoli-dev.github.io/llm-test-reports/index.html#test=CAP-QWEN4-FLASH-NEXT) found two limits to the high scores. Qwen4 scored 96 in Unity, yet the stage-clear panel still blocked stage two. Flash Next could change stages, but its driving game had scene problems that prevented normal play. Glimmer’s driving game ran with frame-dependent scoring. Its Unity project passed ten tests but a player could not leave the title. The benchmark scores stand. Historical user feedback and this run's independent checks used different evaluators, so they cannot establish a common human ranking.

On this M5 Max I would keep Qwen4 as the first choice for complex sites and visual work. I would try Glimmer Q8 as a second check on algorithms or for tasks with limited memory headroom. These are single runs on different software versions with different browsers and background load. The captures document verification. There was no separate user playtest.
