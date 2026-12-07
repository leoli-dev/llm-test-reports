# Qwen4 vs Flash Next on Splash

[English](2026-12-06-qwen4-flash-next-splash.md) | [简体中文](2026-12-06-qwen4-flash-next-splash_CN.md)

**Qwen4-35B-A3B Q8_0 vs Qwen3.8-Flash-Next UD-IQ4_XS**\
December 6, 2026 · Apple M5 Max, 128 GiB · macOS 27.2.1 · Splash 1.7.7 · Orchestrated and verified by Codex

[Project source (private)](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/tree/b8638c4cdc25f3e9cdbc013fa55cdb11753d56d7) · [Standalone GitHub Pages report](https://leoli-dev.github.io/qwen4-35b-vs-qwen38-flash-next-report/) · [Archive provenance and image checksums](../../assets/2026-12-06-qwen4-flash-next-splash/evidence-manifest.json)

Inference and orchestration ran locally on the same machine. Test-time OS was macOS 27.2.1 (26B131), arm64. Splash used INT8 KV, FP32 state and a 96G Metal budget, with one model loaded at a time. The final report leaves the power profile and harness versions unrecorded. Source, raw scores and telemetry links require access to the original repository.

## 1. Overview

With equal weight for each benchmark task, the three reviewers gave Qwen4 **84.75 / 100** and Flash Next **86.20 / 100** for code. Flash Next led by **1.46** points.

The gallery covers 9 visual deliverables, with 53 side-by-side comparisons and two original captures per comparison.

On the original benchmark, Qwen4 scored **750 / 900** and Flash Next scored **734 / 900**. Each led on 4 tasks, and mathematics was a tie. Qwen4 scored higher on the complex website, 2D animation, Three.js scene and Blender interior. Flash Next led on the four algorithm tasks, the utility SPAs, the Three.js game and the Unity game.

Qwen4 spent **2 h 45 min 08 s** across 9 tasks. Flash Next spent **4 h 24 min 49 s**. Qwen4 took **37.6%** less time, and output-token-weighted generation rates were **124.18 vs 68.51 tok/s**. Flash Next hit the wall-clock limit on the algorithms, complex website and 3D scene, so those scores used the artifacts saved by the deadline. Both math runs hit the 32,768-token output cap. `pi` left empty answer files and each model scored 0. The result provides no basis for comparing mathematical correctness.

| Run configuration | Qwen4 | Flash Next |
| --- | --- | --- |
| Splash served model ID | `qwen4-35b-a3b-q8_0` | `qwen3.8-flash-next-ud-iq4_xs` |
| Quantization and local context | Q8_0, 512K | UD-IQ4_XS, 256K |
| Thinking level | `medium` | `medium` |
| On-disk model size | 47.21 GiB | 89.21 GiB |
| Peak host memory during tasks | 120.30 GiB | 121.59 GiB |
| Peak Splash Metal memory during tasks | 88.40 GiB | 95.02 GiB |
| Peak host swap | 170.06 MB | 1,698.50 MB |

Disk sizes and context limits come from the local specifications. Peak host memory uses Active + Wired + Compressed. The Metal peak is the maximum over the full task batch, including cache and allocation growth during execution. [Model specifications](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/specs/model-specs.md)

## 2. Screenshot comparisons

Qwen4 is on the left in each comparison and Flash Next is on the right. The web deliverables were reopened and captured in Thorium. Both original Blender scenes were reopened and rendered from eight interior angles. Unity captures show the title screen and first stage from each macOS build. The paired images preserve proportions and link to the original PNGs.

### 03 Cron workbench

**Default desktop view**

![03 Cron workbench Default desktop view, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/desktop.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/desktop.png)

**Schedule and collision results**

![03 Cron workbench Schedule and collision results, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop-interaction.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/desktop-interaction.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/desktop-interaction.png)

**Theme switch**

![03 Cron workbench Theme switch, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.png)

**390 px mobile viewport**

![03 Cron workbench 390 px mobile viewport, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/mobile.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/mobile.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/mobile.png)

[Qwen4 Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/browser-audit.json) · [Flash Next Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/browser-audit.json)

### 03 JSON/YAML Diff

**Default desktop view**

![03 JSON/YAML Diff Default desktop view, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/desktop.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/desktop.png)

**Structural diff and query results**

![03 JSON/YAML Diff Structural diff and query results, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop-interaction.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/desktop-interaction.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/desktop-interaction.png)

**Theme switch**

![03 JSON/YAML Diff Theme switch, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.png)

**390 px mobile viewport**

![03 JSON/YAML Diff 390 px mobile viewport, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/mobile.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/mobile.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/mobile.png)

[Qwen4 Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/browser-audit.json) · [Flash Next Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/browser-audit.json)

### 03 Regex Railroad

**Default desktop view**

![03 Regex Railroad Default desktop view, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/desktop.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/desktop.png)

**Railroad diagram, captures and replacement results**

![03 Regex Railroad Railroad diagram, captures and replacement results, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop-interaction.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/desktop-interaction.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/desktop-interaction.png)

**Theme switch**

![03 Regex Railroad Theme switch, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.png)

**390 px mobile viewport**

![03 Regex Railroad 390 px mobile viewport, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/mobile.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/mobile.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/mobile.png)

[Qwen4 Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/browser-audit.json) · [Flash Next Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/browser-audit.json)

### 04 Metro trip-planning site

**Map · desktop**

![04 Metro trip-planning site Map · desktop, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-desktop.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/map-desktop.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/map-desktop.png)

**Stations · desktop**

![04 Metro trip-planning site Stations · desktop, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-desktop.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/stations-desktop.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/stations-desktop.png)

**Trip planner · desktop**

![04 Metro trip-planning site Trip planner · desktop, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-desktop.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/planner-desktop.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/planner-desktop.png)

**Service status · desktop**

![04 Metro trip-planning site Service status · desktop, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-desktop.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/ops-desktop.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/ops-desktop.png)

**Map · mobile**

![04 Metro trip-planning site Map · mobile, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-mobile.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/map-mobile.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/map-mobile.png)

**Stations · mobile**

![04 Metro trip-planning site Stations · mobile, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-mobile.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/stations-mobile.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/stations-mobile.png)

**Trip planner · mobile**

![04 Metro trip-planning site Trip planner · mobile, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-mobile.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/planner-mobile.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/planner-mobile.png)

**Service status · mobile**

![04 Metro trip-planning site Service status · mobile, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-mobile.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/ops-mobile.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/ops-mobile.png)

**Stations · theme switch**

![04 Metro trip-planning site Stations · theme switch, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-alternate-theme.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/stations-alternate-theme.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/stations-alternate-theme.png)

**Trip planner · before incident injection**

![04 Metro trip-planning site Trip planner · before incident injection, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-before-incident.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/planner-before-incident.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/planner-before-incident.png)

**Map · after incident injection**

![04 Metro trip-planning site Map · after incident injection, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-incident.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/map-incident.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/map-incident.png)

**Service status · after incident injection**

![04 Metro trip-planning site Service status · after incident injection, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-incident.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/ops-incident.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/ops-incident.png)

**Trip planner · after incident injection**

![04 Metro trip-planning site Trip planner · after incident injection, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-after-incident.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/planner-after-incident.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/planner-after-incident.png)

[Qwen4 Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/04-complex-web-orchestrated/browser-audit.json) · [Flash Next Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/browser-audit.json)

### 05 Rainy-night tram animation

**Sunset**

![05 Rainy-night tram animation Sunset, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/golden-hour.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/05-web-2d-animation/golden-hour.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/05-web-2d-animation/golden-hour.png)

**Blue hour · passing tram**

![05 Rainy-night tram animation Blue hour · passing tram, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/blue-hour-tram.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/05-web-2d-animation/blue-hour-tram.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/05-web-2d-animation/blue-hour-tram.png)

**Midnight**

![05 Rainy-night tram animation Midnight, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/midnight.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/05-web-2d-animation/midnight.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/05-web-2d-animation/midnight.png)

**Midnight · controls collapsed**

![05 Rainy-night tram animation Midnight · controls collapsed, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/midnight-hud-collapsed.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/05-web-2d-animation/midnight-hud-collapsed.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/05-web-2d-animation/midnight-hud-collapsed.png)

[Qwen4 Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/05-web-2d-animation/browser-audit.json) · [Flash Next Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/05-web-2d-animation/browser-audit.json)

### 06 Astronomical library

**Camera 1 · architectural overview**

![06 Astronomical library Camera 1 · architectural overview, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-1.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-1.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-1.png)

**Camera 2 · orrery close-up**

![06 Astronomical library Camera 2 · orrery close-up, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-2.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-2.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-2.png)

**Camera 3 · mezzanine balcony**

![06 Astronomical library Camera 3 · mezzanine balcony, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-3.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-3.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-3.png)

**Camera 4 · dome and starfield**

![06 Astronomical library Camera 4 · dome and starfield, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-4.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-4.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-4.png)

**Camera 5 · desk and telescope**

![06 Astronomical library Camera 5 · desk and telescope, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-5.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-5.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-5.png)

**Warm lighting**

![06 Astronomical library Warm lighting, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/warm-lighting.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/warm-lighting.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/warm-lighting.png)

**Solar-flare lighting**

![06 Astronomical library Solar-flare lighting, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/solar-lighting.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/solar-lighting.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/solar-lighting.png)

[Qwen4 Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/06-web-3d-scene/browser-audit.json) · [Flash Next Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/06-web-3d-scene/browser-audit.json)

### 07 Canyon driving game

**Title**

![07 Canyon driving game Title, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/title.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/title.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/title.png)

**Gameplay**

![07 Canyon driving game Gameplay, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/gameplay.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/gameplay.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/gameplay.png)

**Paused**

![07 Canyon driving game Paused, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/paused.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/paused.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/paused.png)

**Game over**

![07 Canyon driving game Game over, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/game-over.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/game-over.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/game-over.png)

**Restart**

![07 Canyon driving game Restart, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/restart.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/restart.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/restart.png)

[Qwen4 Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/07-threejs-game/browser-audit.json) · [Flash Next Capture record](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/07-threejs-game/browser-audit.json)

### 08 Blender interior

Eight views were rendered in Blender at 1920 × 1080 using each scene's original lighting and materials. The tea close-ups are centered on the respective trays. The other 7 pairs share the same camera placement.

**Southwest wide angle**

![08 Blender interior · Southwest wide angle, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/01-southwest-wide.jpg)

[Qwen4 original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/01-southwest-wide.png) · [Flash Next original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/01-southwest-wide.png)

**From the window towards the sofa**

![08 Blender interior · From the window towards the sofa, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/02-window-reverse.jpg)

[Qwen4 original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/02-window-reverse.png) · [Flash Next original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/02-window-reverse.png)

**Southeast diagonal across the seating area**

![08 Blender interior · Southeast diagonal across the seating area, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/03-southeast-diagonal.jpg)

[Qwen4 original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/03-southeast-diagonal.png) · [Flash Next original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/03-southeast-diagonal.png)

**Front view of the bookshelves**

![08 Blender interior · Front view of the bookshelves, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/04-shelving-front.jpg)

[Qwen4 original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/04-shelving-front.png) · [Flash Next original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/04-shelving-front.png)

**From the sofa towards the window**

![08 Blender interior · From the sofa towards the window, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/05-sofa-to-window.jpg)

[Qwen4 original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/05-sofa-to-window.png) · [Flash Next original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/05-sofa-to-window.png)

**Tea tray and tea set close-up**

![08 Blender interior · Tea tray and tea set close-up, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/06-tea-closeup.jpg)

[Qwen4 original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/06-tea-closeup.png) · [Flash Next original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/06-tea-closeup.png)

**High view of the furniture and floor**

![08 Blender interior · High view of the furniture and floor, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/07-raised-floor-view.jpg)

[Qwen4 original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/07-raised-floor-view.png) · [Flash Next original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/07-raised-floor-view.png)

**Low angle on the pendant and ceiling**

![08 Blender interior · Low angle on the pendant and ceiling, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/08-pendant-upward.jpg)

[Qwen4 original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/08-pendant-upward.png) · [Flash Next original](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/08-pendant-upward.png)

#### User review of the Blender interiors · 2026-12-06

After comparing the interior renders, the user found the overall layouts similar and judged Qwen4 better on the Blender task.

- **Qwen4** had better lighting and looked cleaner and brighter.
- **Flash Next** looked too dark, and the sunlight entered from an implausible angle. Some objects were awkwardly placed, including a picture frame embedded in the bookshelf. The floor texture also looked odd.

### 09 Unity marble game

**Title**

![09 Unity marble game Title, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/title.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/09-unity-game/title.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/09-unity-game/title.png)

**Stage 1 · default camera**

![09 Unity marble game Stage 1 · default camera, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/gameplay.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/09-unity-game/gameplay.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/09-unity-game/gameplay.png)

**Stage 1 · orbit camera**

![09 Unity marble game Stage 1 · orbit camera, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/orbit.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/09-unity-game/orbit.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/09-unity-game/orbit.png)

**Stage 1 · paused**

![09 Unity marble game Stage 1 · paused, Qwen4 left and Flash Next right](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/paused.jpg)

[Qwen4 Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/09-unity-game/paused.png) · [Flash Next Original](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/09-unity-game/paused.png)

## 3. Three-reviewer code assessment

Each reviewer scored code quality, logical correctness and architecture from 0 to 100 for each deliverable. Code quality covers readability, error handling and test organization. Logical correctness covers the specification, edge cases and algorithms. Architecture covers responsibility boundaries, dependencies and performance design. Scores of 95–100 indicate excellent work, 85–94 solid work, 70–84 noticeable gaps, 50–69 major issues and scores below 50 incomplete work or severe omissions.

Orca launched Claude and Antigravity separately with the same scoring brief. Both independently inspected the source and existing build and test evidence. Codex took part in the original benchmark verification and scored the code separately for this assessment. Each reviewer recorded source paths, line numbers and reasons for the scores. [Codex](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/review/codex.json) · [Claude Opus 5.5 medium](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/review/claude.json) · [Antigravity Neon high](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/review/neon.json)

### Summary by benchmark task

For each dimension, the table first averages the three reviewers, then weights the three dimensions equally. The subprojects of tasks 02 and 03 are averaged within their task. The overall score gives equal weight to the 8 tasks with code. Scores and differences use unrounded values and are displayed to two decimal places.

| Task | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 overall | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next overall | Qwen4 − Flash Next |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 Mathematics | — | — | — | — | — | — | — | — | — |
| 02 Algorithms in four languages | 89.00 | 90.92 | 89.42 | 89.78 | 90.25 | 95.33 | 92.83 | 92.81 | −3.03 |
| 03 Three utility SPAs | 82.00 | 76.22 | 81.67 | 79.96 | 87.00 | 81.22 | 89.56 | 85.93 | −5.96 |
| 04 Metro trip-planning site | 86.67 | 80.33 | 87.00 | 84.67 | 85.67 | 84.67 | 89.33 | 86.56 | −1.89 |
| 05 Rainy-night tram animation | 83.67 | 87.33 | 81.00 | 84.00 | 76.33 | 75.33 | 72.67 | 74.78 | +9.22 |
| 06 Astronomical library | 89.67 | 90.00 | 91.00 | 90.22 | 85.67 | 84.33 | 89.00 | 86.33 | +3.89 |
| 07 Canyon driving game | 82.67 | 72.33 | 82.00 | 79.00 | 91.00 | 85.67 | 93.33 | 90.00 | −11.00 |
| 08 Blender interior | 88.33 | 91.33 | 88.33 | 89.33 | 83.33 | 83.33 | 83.67 | 83.44 | +5.89 |
| 09 Unity marble game | 84.00 | 72.00 | 87.00 | 81.00 | 90.00 | 88.33 | 91.00 | 89.78 | −8.78 |
| **Overall · 8 equally weighted tasks** | 85.75 | 82.56 | 85.93 | 84.75 | 86.16 | 84.78 | 87.67 | 86.20 | −1.46 |

### Scores by project

#### 01 Mathematics

Both answer files were empty, so all three reviewers marked this task not applicable. [Qwen4 answers](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/answers.md) · [Flash Next answers](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/answers.md)

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | — | — | — | — | — | — | — | — |
| Claude Opus 5.5 medium | — | — | — | — | — | — | — | — |
| Antigravity Neon high | — | — | — | — | — | — | — | — |

#### 02-C1 Dynamic maximum subarray and reversal

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 93 | 96 | 94 | 94.33 | 90 | 95 | 94 | 93.00 |
| Claude Opus 5.5 medium | 92 | 95 | 90 | 92.33 | 86 | 95 | 88 | 89.67 |
| Antigravity Neon high | 91 | 94 | 92 | 92.33 | 90 | 95 | 92 | 92.33 |
| **Mean across reviewers** | **92.00** | **95.00** | **92.00** | **93.00** | **88.67** | **95.00** | **91.33** | **91.67** |

Qwen4 − Flash Next is **+1.33** points. Qwen4 leads.

#### 02-C2 Minimum-cost maximum flow

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 91 | 94 | 94 | 93.00 | 94 | 96 | 95 | 95.00 |
| Claude Opus 5.5 medium | 90 | 93 | 89 | 90.67 | 89 | 95 | 90 | 91.33 |
| Antigravity Neon high | 89 | 88 | 90 | 89.00 | 93 | 96 | 94 | 94.33 |
| **Mean across reviewers** | **90.00** | **91.67** | **91.00** | **90.89** | **92.00** | **95.67** | **93.00** | **93.56** |

Qwen4 − Flash Next is **−2.67** points. Flash Next leads.

#### 02-C3 k-th distinct substring

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 89 | 83 | 87 | 86.33 | 93 | 97 | 96 | 95.33 |
| Claude Opus 5.5 medium | 88 | 92 | 88 | 89.33 | 86 | 94 | 90 | 90.00 |
| Antigravity Neon high | 85 | 81 | 86 | 84.00 | 89 | 94 | 93 | 92.00 |
| **Mean across reviewers** | **87.33** | **85.33** | **87.00** | **86.56** | **89.33** | **95.00** | **93.00** | **92.44** |

Qwen4 − Flash Next is **−5.89** points. Flash Next leads.

#### 02-C4 Offline dynamic connectivity

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 90 | 95 | 91 | 92.00 | 93 | 96 | 95 | 94.67 |
| Claude Opus 5.5 medium | 84 | 92 | 87 | 87.67 | 88 | 95 | 92 | 91.67 |
| Antigravity Neon high | 86 | 88 | 85 | 86.33 | 92 | 96 | 95 | 94.33 |
| **Mean across reviewers** | **86.67** | **91.67** | **87.67** | **88.67** | **91.00** | **95.67** | **94.00** | **93.56** |

Qwen4 − Flash Next is **−4.89** points. Flash Next leads.

#### 03 Cron workbench

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 87 | 79 | 83 | 83.00 | 92 | 82 | 92 | 88.67 |
| Claude Opus 5.5 medium | 79 | 75 | 83 | 79.00 | 82 | 73 | 85 | 80.00 |
| Antigravity Neon high | 82 | 74 | 81 | 79.00 | 88 | 80 | 90 | 86.00 |
| **Mean across reviewers** | **82.67** | **76.00** | **82.33** | **80.33** | **87.33** | **78.33** | **89.00** | **84.89** |

Qwen4 − Flash Next is **−4.56** points. Flash Next leads.

#### 03 JSON/YAML Diff

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 92 | 91 | 92 | 91.67 | 92 | 91 | 93 | 92.00 |
| Claude Opus 5.5 medium | 81 | 83 | 80 | 81.33 | 84 | 81 | 86 | 83.67 |
| Antigravity Neon high | 82 | 76 | 85 | 81.00 | 86 | 79 | 89 | 84.67 |
| **Mean across reviewers** | **85.00** | **83.33** | **85.67** | **84.67** | **87.33** | **83.67** | **89.33** | **86.78** |

Qwen4 − Flash Next is **−2.11** points. Flash Next leads.

#### 03 Regex Railroad

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 84 | 78 | 80 | 80.67 | 91 | 86 | 93 | 90.00 |
| Claude Opus 5.5 medium | 79 | 70 | 77 | 75.33 | 84 | 83 | 87 | 84.67 |
| Antigravity Neon high | 72 | 60 | 74 | 68.67 | 84 | 76 | 91 | 83.67 |
| **Mean across reviewers** | **78.33** | **69.33** | **77.00** | **74.89** | **86.33** | **81.67** | **90.33** | **86.11** |

Qwen4 − Flash Next is **−11.22** points. Flash Next leads.

#### 04 Metro trip-planning site

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 92 | 91 | 92 | 91.67 | 89 | 83 | 88 | 86.67 |
| Claude Opus 5.5 medium | 86 | 77 | 85 | 82.67 | 77 | 83 | 86 | 82.00 |
| Antigravity Neon high | 82 | 73 | 84 | 79.67 | 91 | 88 | 94 | 91.00 |
| **Mean across reviewers** | **86.67** | **80.33** | **87.00** | **84.67** | **85.67** | **84.67** | **89.33** | **86.56** |

Qwen4 − Flash Next is **−1.89** points. Flash Next leads.

#### 05 Rainy-night tram animation

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 87 | 93 | 85 | 88.33 | 82 | 87 | 78 | 82.33 |
| Claude Opus 5.5 medium | 80 | 85 | 76 | 80.33 | 73 | 74 | 69 | 72.00 |
| Antigravity Neon high | 84 | 84 | 82 | 83.33 | 74 | 65 | 71 | 70.00 |
| **Mean across reviewers** | **83.67** | **87.33** | **81.00** | **84.00** | **76.33** | **75.33** | **72.67** | **74.78** |

Qwen4 − Flash Next is **+9.22** points. Qwen4 leads.

#### 06 Astronomical library

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 93 | 92 | 93 | 92.67 | 91 | 88 | 91 | 90.00 |
| Claude Opus 5.5 medium | 84 | 86 | 85 | 85.00 | 79 | 84 | 86 | 83.00 |
| Antigravity Neon high | 92 | 92 | 95 | 93.00 | 87 | 81 | 90 | 86.00 |
| **Mean across reviewers** | **89.67** | **90.00** | **91.00** | **90.22** | **85.67** | **84.33** | **89.00** | **86.33** |

Qwen4 − Flash Next is **+3.89** points. Qwen4 leads.

#### 07 Canyon driving game

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 89 | 90 | 87 | 88.67 | 94 | 93 | 95 | 94.00 |
| Claude Opus 5.5 medium | 81 | 79 | 75 | 78.33 | 88 | 86 | 90 | 88.00 |
| Antigravity Neon high | 78 | 48 | 84 | 70.00 | 91 | 78 | 95 | 88.00 |
| **Mean across reviewers** | **82.67** | **72.33** | **82.00** | **79.00** | **91.00** | **85.67** | **93.33** | **90.00** |

Qwen4 − Flash Next is **−11.00** points. Flash Next leads.

#### 08 Blender interior

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 89 | 94 | 88 | 90.33 | 88 | 93 | 88 | 89.67 |
| Claude Opus 5.5 medium | 84 | 86 | 84 | 84.67 | 82 | 79 | 82 | 81.00 |
| Antigravity Neon high | 92 | 94 | 93 | 93.00 | 80 | 78 | 81 | 79.67 |
| **Mean across reviewers** | **88.33** | **91.33** | **88.33** | **89.33** | **83.33** | **83.33** | **83.67** | **83.44** |

Qwen4 − Flash Next is **+5.89** points. Qwen4 leads.

#### 09 Unity marble game

| Reviewer | Qwen4 code | Qwen4 logic | Qwen4 architecture | Qwen4 mean | Flash Next code | Flash Next logic | Flash Next architecture | Flash Next mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 93 | 76 | 93 | 87.33 | 95 | 94 | 95 | 94.67 |
| Claude Opus 5.5 medium | 81 | 82 | 86 | 83.00 | 86 | 85 | 87 | 86.00 |
| Antigravity Neon high | 78 | 58 | 82 | 72.67 | 89 | 86 | 91 | 88.67 |
| **Mean across reviewers** | **84.00** | **72.00** | **87.00** | **81.00** | **90.00** | **88.33** | **91.00** | **89.78** |

Qwen4 − Flash Next is **−8.78** points. Flash Next leads.

## 4. Original benchmark scores

Each task is worth up to 100 points. Table scores link to score breakdowns. Independent checks used the same rubric and interactions for both models. The three tasks that reached the wall-clock limit were scored on the deliverables available by the deadline. [Scoring rubric](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/eval/RUBRIC.md) · [Workflow](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/WORKFLOW.md)

| Task | Harness | Qwen4 | Flash Next | Qwen4 − Flash Next | Lead |
| --- | --- | ---: | ---: | ---: | --- |
| 01 Mathematics | `pi` without tools | [0](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/_eval/grade.json) | [0](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/_eval/grade.json) | 0 | Tie |
| 02 Algorithms in four languages | `dsh` | [97](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_eval/grade.json) | [100](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_eval/grade.json) | −3 | Flash Next |
| 03 Three utility SPAs | `pi` | [91](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/03-spa-tools/_eval/grade.json) | [94](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/03-spa-tools/_eval/grade.json) | −3 | Flash Next |
| 04 Complex multi-agent website | `dsh` | [94](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_eval/grade.json) | [86](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_eval/grade.json) | +8 | Qwen4 |
| 05 2D tram animation | `pi` | [94](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/05-web-2d-animation/_eval/grade.json) | [89](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/05-web-2d-animation/_eval/grade.json) | +5 | Qwen4 |
| 06 Three.js astronomy scene | `dsh` | [93](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/06-web-3d-scene/_eval/grade.json) | [87](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/06-web-3d-scene/_eval/grade.json) | +6 | Qwen4 |
| 07 Three.js canyon game | `pi` | [93](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/07-threejs-game/_eval/grade.json) | [96](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/07-threejs-game/_eval/grade.json) | −3 | Flash Next |
| 08 Blender interior design | `dsh` | [92](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/08-blender-interior/_eval/grade.json) | [84](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/08-blender-interior/_eval/grade.json) | +8 | Qwen4 |
| 09 Unity marble game | `pi` | [96](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_eval/grade.json) | [98](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_eval/grade.json) | −2 | Flash Next |
| **Total** | **5 pi tasks / 4 dsh tasks** | **750 / 900** | **734 / 900** | **+16** | **Qwen4** |

The official task 02 verifier passed 13 oracle cases for both models. [Qwen4 verification](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_eval-coding.json) · [Flash Next verification](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_eval-coding.json)

Task 04 delegation logs show 11 subagents for Qwen4 and 6 for Flash Next. The subagents inherited the Splash model ID and medium thinking configuration from their parent agent. [Qwen4 orchestration audit](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_eval/orchestration-audit.json) · [Flash Next orchestration audit](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_eval/orchestration-audit.json)

Unity EditMode and PlayMode passed 8/8 and 5/5 tests for Qwen4, and 12/12 and 9/9 for Flash Next. [Qwen4 build and tests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_eval/artifact-audit.json) · [Flash Next build and tests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_eval/artifact-audit.json)

## 5. Performance telemetry

All 18 runs recorded CPU, GPU, memory, prefill rate, generation rate and TTFT. Each batch ran 9 tasks in sequence and together they produced **23,255 host samples** and **1,732 completed requests**. Prefill rate divides uncached input tokens by Splash's `own prefill` time. Generation rate divides total output tokens by the sum of request generation times. TTFT and generation rates come from Splash request logs, including subagent requests. Output lengths, cache shares and concurrent agent activity can affect cross-task aggregates.

The sampler targeted a 1.0-second interval. Median per-task intervals were **1.09 s** for Qwen4 and **1.09–1.15 s** for Flash Next, with maximum gaps of **1.30 s** and **1.72 s** respectively. Host utilization includes other activity on the same machine and the compiles and renders initiated by the models. Metal peaks are high-water marks reported by Splash and can carry over from an earlier task.

The user paused a Cron job that called Splash every 10 minutes during Qwen4 task 06. The corresponding short-request pattern was no longer observed after the pause. The raw logs retain all requests and the sensitivity check recalculates metrics using identifiable request characteristics. Qwen4's weighted generation rate still rounded to **124.18 tok/s** and its mean TTFT rose by **13.38 ms**. Filtering adjusts the request statistics. The original measurements still include resource contention during the run.

### Inference throughput, latency and elapsed time

| Task | Model | Weighted / cold prefill (tok/s) | Prefill p50 / max | Weighted generation (tok/s) | Generation p50 / p95 / max | tok/cycle | First TTFT (ms) | Mean cold TTFT | TTFT mean / p50 / p95 / max | Elapsed (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | Qwen4 | 3,861.45 / 3,861.45 | 3,861.45 / 3,861.45 | 230.80 | 230.80 / 230.80 / 230.80 | 4.70 | 405.35 | 405.35 | 405.35 / 405.35 / 405.35 / 405.35 | 143 |
| 01 | Flash Next | 2,050.92 / 2,050.92 | 2,050.92 / 2,050.92 | 99.30 | 99.30 / 99.30 / 99.30 | 3.50 | 756.79 | 756.79 | 756.79 / 756.79 / 756.79 / 756.79 | 331 |
| 02 | Qwen4 | 2,134.26 / 3,640.11 | 1,070.69 / 3,724.66 | 113.45 | 124.10 / 207.87 / 279.30 | 3.77 | 2,942.23 | 2,427.73 | 297.62 / 124.66 / 1,107.18 / 5,534.20 | 1,145 |
| 02 | Flash Next | 867.70 / 1,320.81 | 501.68 / 1,716.08 | 56.25 | 70.50 / 155.48 / 176.20 | 4.62 | 8,368.34 | 8,368.34 | 1,996.91 / 272.49 / 7,390.98 / 84,922.00 | 2,100 |
| 03 | Qwen4 | 2,048.68 / 4,186.22 | 1,114.38 / 4,186.22 | 184.20 | 184.50 / 278.81 / 556.60 | 4.59 | 2,784.48 | 2,784.48 | 267.46 / 111.63 / 1,356.80 / 2,784.48 | 1,028 |
| 03 | Flash Next | 880.78 / 2,388.11 | 467.04 / 2,388.11 | 94.11 | 96.20 / 144.15 / 223.10 | 4.67 | 4,921.41 | 4,921.41 | 487.27 / 245.26 / 1,837.99 / 4,921.41 | 1,382 |
| 04 | Qwen4 | 2,591.43 / — | 1,394.41 / 4,146.08 | 94.22 | 99.30 / 192.14 / 312.50 | 3.72 | 1,182.24 | — | 2,495.60 / 603.69 / 8,401.94 / 86,217.80 | 2,162 |
| 04 | Flash Next | 904.71 / — | 483.15 / 1,523.76 | 48.00 | 58.00 / 114.90 / 144.00 | 4.45 | 3,216.20 | — | 3,321.61 / 352.69 / 20,527.98 / 42,362.20 | 3,601 |
| 05 | Qwen4 | 1,987.80 / — | 1,246.53 / 3,407.39 | 160.85 | 155.45 / 200.22 / 230.20 | 3.38 | 357.67 | — | 352.61 / 113.07 / 1,458.24 / 1,832.91 | 372 |
| 05 | Flash Next | 964.40 / — | 649.09 / 1,942.74 | 86.94 | 104.00 / 283.60 / 310.20 | 4.93 | 690.52 | — | 2,315.92 / 195.42 / 7,542.44 / 22,261.20 | 644 |
| 06 | Qwen4 | 2,490.12 / 2,706.19 | 1,197.77 / 4,199.47 | 150.79 | 161.80 / 284.08 / 358.30 | 4.09 | 1,076.25 | 91,895.30 | 1,280.37 / 141.30 / 1,157.97 / 91,895.30 | 2,495 |
| 06 | Flash Next | 1,324.80 / — | 506.33 / 1,626.36 | 88.18 | 106.70 / 179.18 / 246.80 | 4.85 | 3,196.84 | — | 1,583.19 / 225.65 / 3,052.65 / 55,712.50 | 2,701 |
| 07 | Qwen4 | 1,738.32 / — | 1,016.29 / 3,484.77 | 158.01 | 172.00 / 231.84 / 257.00 | 4.00 | 387.60 | — | 175.42 / 133.15 / 543.31 / 928.64 | 598 |
| 07 | Flash Next | 909.75 / — | 674.74 / 1,862.67 | 93.07 | 100.50 / 158.54 / 183.40 | 4.60 | 726.14 | — | 526.50 / 230.44 / 2,056.71 / 7,122.29 | 2,183 |
| 08 | Qwen4 | 2,393.40 / — | 1,691.50 / 3,887.95 | 150.30 | 155.25 / 240.93 / 307.00 | 3.65 | 1,241.02 | — | 412.93 / 156.42 / 1,313.91 / 10,331.30 | 1,250 |
| 08 | Flash Next | 911.98 / — | 737.20 / 1,463.96 | 88.93 | 96.05 / 195.31 / 329.30 | 4.68 | 3,294.97 | — | 619.44 / 295.10 / 3,249.89 / 4,994.09 | 1,536 |
| 09 | Qwen4 | 2,214.20 / — | 996.50 / 3,840.45 | 159.51 | 166.45 / 224.56 / 327.10 | 3.93 | 491.32 | — | 275.55 / 102.58 / 1,471.69 / 3,986.31 | 715 |
| 09 | Flash Next | 1,040.76 / — | 592.91 / 1,889.42 | 110.88 | 136.65 / 245.71 / 314.40 | 5.59 | 1,075.90 | — | 343.35 / 182.77 / 899.44 / 7,810.68 | 1,411 |

### Host and Splash resources

| Task | Model | CPU mean / p95 / max (%) | Splash CPU mean / max (%) | GPU mean / p95 / max (%) | Mean renderer utilization (%) | Mean tiler utilization (%) | Host RAM mean / max (GiB) | Host RAM mean / max (%) | Peak non-free host RAM (GiB) | Peak swap (MB) | Peak Splash RSS (GiB) | Splash Metal mean / peak (GiB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | Qwen4 | 12.03 / 16.30 / 25.89 | 0.86 / 1.60 | 94.53 / 98.00 / 98.00 | 84.42 | 3.46 | 79.59 / 80.91 | 62.18 / 63.21 | 117.01 | 170.06 | 0.71 | 37.67 / 37.87 |
| 01 | Flash Next | 24.71 / 78.95 / 98.28 | 0.67 / 1.30 | 78.88 / 95.00 / 99.00 | 4.12 | 0.07 | 89.75 / 91.17 | 70.12 / 71.23 | 107.82 | 117.31 | 0.64 | 63.45 / 63.95 |
| 02 | Qwen4 | 14.18 / 23.62 / 44.44 | 1.10 / 6.10 | 87.39 / 98.00 / 99.00 | 80.42 | 3.40 | 84.33 / 89.85 | 65.88 / 70.19 | 122.65 | 117.31 | 0.60 | 42.54 / 46.73 |
| 02 | Flash Next | 34.18 / 80.80 / 100.00 | 0.45 / 5.90 | 54.88 / 99.00 / 100.00 | 49.81 | 5.94 | 101.30 / 106.01 | 79.14 / 82.82 | 127.88 | 117.31 | 0.55 | 70.38 / 72.79 |
| 03 | Qwen4 | 9.53 / 13.25 / 27.01 | 0.52 / 5.10 | 77.58 / 97.00 / 99.00 | 70.35 | 5.82 | 92.24 / 94.44 | 72.06 / 73.78 | 127.30 | 117.31 | 0.86 | 49.99 / 53.41 |
| 03 | Flash Next | 46.46 / 82.00 / 98.47 | 0.91 / 11.40 | 92.56 / 98.00 / 100.00 | 85.78 | 1.64 | 108.60 / 112.07 | 84.84 / 87.56 | 127.90 | 117.31 | 0.53 | 77.52 / 82.47 |
| 04 | Qwen4 | 7.25 / 12.52 / 85.72 | 0.86 / 5.70 | 84.03 / 97.00 / 99.00 | 51.89 | 0.99 | 97.37 / 103.64 | 76.07 / 80.97 | 127.88 | 117.31 | 0.73 | 62.08 / 71.85 |
| 04 | Flash Next | 28.19 / 72.55 / 99.47 | 0.79 / 9.50 | 78.53 / 98.00 / 99.00 | 24.78 | 0.28 | 116.63 / 119.71 | 91.11 / 93.53 | 127.93 | 117.31 | 0.23 | 90.55 / 94.76 |
| 05 | Qwen4 | 5.36 / 9.10 / 19.68 | 0.76 / 24.50 | 72.61 / 93.95 / 99.00 | 29.21 | 0.54 | 103.94 / 104.98 | 81.20 / 82.02 | 127.85 | 117.31 | 0.67 | 72.61 / 73.55 |
| 05 | Flash Next | 44.00 / 83.91 / 99.10 | 0.84 / 23.10 | 69.53 / 99.00 / 100.00 | 8.34 | 0.06 | 118.53 / 120.17 | 92.60 / 93.88 | 127.93 | 117.31 | 0.35 | 93.82 / 94.76 |
| 06 | Qwen4 | 21.59 / 79.68 / 93.32 | 0.49 / 23.50 | 53.62 / 97.00 / 99.00 | 31.54 | 1.68 | 107.54 / 111.50 | 84.02 / 87.11 | 127.88 | 117.31 | 0.76 | 78.40 / 82.81 |
| 06 | Flash Next | 39.00 / 89.14 / 100.00 | 0.45 / 18.70 | 53.28 / 99.00 / 100.00 | 8.35 | 0.01 | 118.54 / 120.37 | 92.61 / 94.04 | 127.93 | 117.31 | 0.26 | 94.16 / 95.01 |
| 07 | Qwen4 | 11.45 / 18.21 / 78.04 | 0.86 / 8.60 | 91.56 / 98.00 / 99.00 | 84.16 | 4.36 | 112.04 / 113.70 | 87.53 / 88.83 | 127.88 | 117.31 | 0.55 | 84.18 / 85.94 |
| 07 | Flash Next | 28.77 / 81.07 / 100.00 | 0.69 / 34.30 | 84.39 / 98.00 / 100.00 | 54.99 | 1.31 | 118.53 / 119.78 | 92.60 / 93.58 | 127.92 | 117.31 | 0.39 | 93.99 / 95.02 |
| 08 | Qwen4 | 10.76 / 22.27 / 100.00 | 0.68 / 15.50 | 80.53 / 98.00 / 99.00 | 60.71 | 2.27 | 112.85 / 120.30 | 88.17 / 93.99 | 127.92 | 117.31 | 0.46 | 86.64 / 88.05 |
| 08 | Flash Next | 28.03 / 96.54 / 100.00 | 0.57 / 18.50 | 79.47 / 99.00 / 100.00 | 33.86 | 0.98 | 114.63 / 121.59 | 89.55 / 94.99 | 127.91 | 1,698.50 | 0.40 | 89.47 / 95.02 |
| 09 | Qwen4 | 18.74 / 53.14 / 98.67 | 0.59 / 16.80 | 63.14 / 99.00 / 100.00 | 36.33 | 2.51 | 112.92 / 116.74 | 88.22 / 91.20 | 127.88 | 117.31 | 0.46 | 86.64 / 88.40 |
| 09 | Flash Next | 13.52 / 35.95 / 100.00 | 0.38 / 5.10 | 64.46 / 97.00 / 100.00 | 35.57 | 1.39 | 113.13 / 119.37 | 88.38 / 93.26 | 127.88 | 1,698.50 | 0.22 | 88.62 / 95.02 |

### Requests, token counts and sampling evidence

| Task | Model | Total / cold requests | Input / cached / output tokens | Samples | Sampling interval median / max (s) | Raw records |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Qwen4 | 1 / 1 | 1,563 / 0 / 32,768 | 131 | 1.09 / 1.11 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/_meta/perf-timeseries.jsonl) |
| 01 | Flash Next | 1 / 1 | 1,551 / 0 / 32,768 | 299 | 1.09 / 1.29 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/_meta/perf-timeseries.jsonl) |
| 02 | Qwen4 | 143 / 2 | 8,023,331 / 7,959,616 / 232,925 | 1,042 | 1.09 / 1.17 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_meta/perf-timeseries.jsonl) |
| 02 | Flash Next | 89 / 1 | 3,677,614 / 3,572,512 / 111,222 | 1,892 | 1.09 / 1.58 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_meta/perf-timeseries.jsonl) |
| 03 | Qwen4 | 114 / 1 | 10,683,445 / 10,621,120 / 136,861 | 945 | 1.09 / 1.11 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/03-spa-tools/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/03-spa-tools/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/03-spa-tools/_meta/perf-timeseries.jsonl) |
| 03 | Flash Next | 115 / 1 | 10,317,238 / 10,267,936 / 117,700 | 1,190 | 1.15 / 1.64 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/03-spa-tools/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/03-spa-tools/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/03-spa-tools/_meta/perf-timeseries.jsonl) |
| 04 | Qwen4 | 265 / 0 | 13,062,514 / 12,751,008 / 483,505 | 1,983 | 1.09 / 1.30 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_meta/perf-timeseries.jsonl) |
| 04 | Flash Next | 193 / 0 | 11,577,685 / 11,307,488 / 398,501 | 3,191 | 1.10 / 1.59 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_meta/perf-timeseries.jsonl) |
| 05 | Qwen4 | 26 / 0 | 1,309,062 / 1,290,880 / 54,885 | 342 | 1.09 / 1.12 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/05-web-2d-animation/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/05-web-2d-animation/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/05-web-2d-animation/_meta/perf-timeseries.jsonl) |
| 05 | Flash Next | 20 / 0 | 1,029,810 / 985,152 / 44,127 | 560 | 1.14 / 1.48 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/05-web-2d-animation/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/05-web-2d-animation/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/05-web-2d-animation/_meta/perf-timeseries.jsonl) |
| 06 | Qwen4 | 108 / 1 | 19,632,549 / 19,368,640 / 240,896 | 2,288 | 1.09 / 1.27 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/06-web-3d-scene/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/06-web-3d-scene/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/06-web-3d-scene/_meta/perf-timeseries.jsonl) |
| 06 | Flash Next | 96 / 0 | 8,341,236 / 8,139,968 / 140,498 | 2,429 | 1.09 / 1.72 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/06-web-3d-scene/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/06-web-3d-scene/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/06-web-3d-scene/_meta/perf-timeseries.jsonl) |
| 07 | Qwen4 | 53 / 0 | 3,804,073 / 3,787,936 / 88,332 | 547 | 1.09 / 1.16 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/07-threejs-game/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/07-threejs-game/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/07-threejs-game/_meta/perf-timeseries.jsonl) |
| 07 | Flash Next | 134 / 0 | 16,494,380 / 16,430,272 / 176,987 | 1,949 | 1.09 / 1.60 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/07-threejs-game/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/07-threejs-game/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/07-threejs-game/_meta/perf-timeseries.jsonl) |
| 08 | Qwen4 | 88 / 0 | 11,139,963 / 11,053,088 / 144,374 | 1,147 | 1.09 / 1.26 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/08-blender-interior/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/08-blender-interior/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/08-blender-interior/_meta/perf-timeseries.jsonl) |
| 08 | Flash Next | 74 / 0 | 7,059,311 / 7,017,536 / 106,008 | 1,370 | 1.10 / 1.64 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/08-blender-interior/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/08-blender-interior/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/08-blender-interior/_meta/perf-timeseries.jsonl) |
| 09 | Qwen4 | 62 / 0 | 4,431,772 / 4,393,984 / 76,446 | 654 | 1.09 / 1.26 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_meta/perf-timeseries.jsonl) |
| 09 | Flash Next | 150 / 0 | 14,016,140 / 13,962,592 / 106,069 | 1,296 | 1.09 / 1.24 | [Summary](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_meta/perf-summary.json) · [Requests](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_meta/splash-requests.jsonl) · [Samples](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_meta/perf-timeseries.jsonl) |

### Aggregate across tasks

| Model | Tasks | Total elapsed (s) | Requests | Output tokens | Weighted prefill (tok/s) | Weighted cold prefill (tok/s) | Weighted generation (tok/s) | Mean TTFT (ms) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen4 | 9 | 9,908 | 860 | 1,490,992 | 2,403.37 | 2,820.41 | 124.18 | 1,098.79 |
| Flash Next | 9 | 15,889 | 872 | 1,233,880 | 986.99 | 1,734.05 | 68.51 | 1,424.07 |

### Sensitivity check for suspected background requests

The sensitivity check excludes repeated requests with thinking disabled and input/output counts of 954/2 or 1,278/12 tokens. The source of the calls was not independently verified. The main tables and raw telemetry retain all requests.

| Model | Requests excluded | Prefill original / adjusted (tok/s) | Generation original / adjusted (tok/s) | Mean TTFT original / adjusted (ms) |
| --- | --- | --- | --- | --- |
| Qwen4 | 13 | 2,403.37 / 2,404.56 | 124.18 / 124.18 | 1,098.79 / 1,112.17 |
| Flash Next | 0 | 986.99 / 986.99 | 68.51 / 68.51 | 1,424.07 / 1,424.07 |

The original benchmark ran each model on each task once, with the Qwen4 batch first. The results apply to the recorded machine, quantization, context limits and task configuration. [Task definitions](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/tasks/README.md) · [Raw records](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/tree/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs)

## 6. Overall conclusions

**Qwen4 earned the higher benchmark total and completed the suite faster. Flash Next had the higher code-review average and the more complete Unity play experience.** Their strengths varied by task. The canyon game, in particular, shows why code scores and actual playability should be assessed separately.

### Benchmark scores and speed

The original benchmark scored Qwen4 **750 / 900** and Flash Next **734 / 900**. Each led on 4 tasks, and both scored 0 on mathematics. Both math answer files were empty after the 32,768-token output cap, so that task could not distinguish mathematical ability. Net elapsed time across the 9 tasks was **2 h 45 min 08 s** for Qwen4 and **4 h 24 min 49 s** for Flash Next, a **37.6%** reduction for Qwen4. Weighted generation rates were **124.18 vs 68.51 tok/s**, and peak Splash Metal memory was **88.40 vs 95.02 GiB**. Flash Next hit the wall-clock limit on 3 tasks, the four-language algorithms, complex website and astronomical library. The benchmark scored the artifacts saved by those deadlines.

### Three-reviewer code assessment

With equal weight for each of the 8 tasks with source code, all three reviewers gave Flash Next the higher architecture score and overall code-review average. The size of the lead varied by reviewer.

| Reviewer | Qwen4 architecture | Flash Next architecture | Qwen4 overall | Flash Next overall |
| --- | ---: | ---: | ---: | ---: |
| Codex | 89.31 | 90.33 | 89.44 | 90.26 |
| Claude Opus 5.5 medium | 82.44 | 84.50 | 82.82 | 83.18 |
| Antigravity Neon high | 86.03 | 88.19 | 81.98 | 85.17 |
| **Mean across reviewers** | **85.93** | **87.67** | **84.75** | **86.20** |

Flash Next's code-review advantages were concentrated in the utility SPAs, canyon game and Unity game. Qwen4 led the code review on the rainy-night tram animation, astronomical library and Blender interior. The complex website also illustrates the difference between the scoring methods. Qwen4 led the original benchmark **94 to 86**, while Flash Next had a small code-review lead of **86.56 to 84.67**.

### How hands-on review affects the verdict

- **Rainy-night tram animation.** The user found Qwen4's wind and rain more detailed and realistic, with average puddle reflections. Flash Next had better lanterns, buildings, reflections and tram construction, with noticeably weaker wind and rain.
- **Astronomical library.** The user preferred Qwen4's overall interface and found its mouse dragging worked, but all Vantage buttons had camera-switching errors. Flash Next's camera buttons worked. Its initial aspect ratio needed a window resize to recover, and mouse dragging did not work.
- **Canyon driving game.** Hands-on play reversed the ranking. Flash Next led the original benchmark **96 to 93** and code review **90.00 to 79.00**. In the user's playtest, Qwen4 felt mostly complete, with simpler visuals and slight inaccuracies in item contact detection. Flash Next's visuals were somewhat more elaborate, but ground-texture and obstacle-placement judgment problems prevented normal play.
- **Blender interior.** This was the clearest agreement across the original benchmark, code review and user experience. The layouts were similar. The user found Qwen4's lighting better and the result cleaner and brighter. Flash Next looked too dark, with sunlight entering at an implausible angle, a picture frame embedded in shelving and an odd floor texture.
- **Unity marble game.** The original benchmark and code review favored Flash Next, and the user also gave it a **pass**. It could advance to the next stage, with remaining UI overlap and difficult movement controls. Qwen4 received **96** on the original benchmark, but **Stage Clear!** still blocked the second stage after **Next Stage**. The user gave it a **fail**. [Original Qwen4 Unity stage-transition screenshot](../../assets/2026-12-06-qwen4-flash-next-splash/evidence/09-unity-game/qwen4-stage-2-overlay.png)

On this M5 Max, Qwen4's strengths were delivery speed, the original benchmark total, the completeness of the canyon play experience and the Blender renders. Flash Next had stronger code scores for the algorithms and utility SPAs, and a better Unity stage transition. Each model ran each task once, with Qwen4 first. The quantizations and context settings differed. These conclusions apply to the observed runs, especially the two games, where the user's pass or fail judgment depended on whether play could continue through the core flow.
