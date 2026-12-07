# Qwen4 对 Flash Next 的 Splash 本机基准

[English](2026-12-06-qwen4-flash-next-splash.md) | [简体中文](2026-12-06-qwen4-flash-next-splash_CN.md)

**Qwen4-35B-A3B Q8_0 与 Qwen3.8-Flash-Next UD-IQ4_XS**\
2026 年 12 月 6 日 · Apple M5 Max，128 GiB · macOS 27.2.1 · Splash 1.7.7 · Codex 编排与验收

[项目源码（私有）](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/tree/b8638c4cdc25f3e9cdbc013fa55cdb11753d56d7) · [独立 GitHub Pages 报告](https://leoli-dev.github.io/qwen4-35b-vs-qwen38-flash-next-report/) · [归档来源和图像校验值](../../assets/2026-12-06-qwen4-flash-next-splash/evidence-manifest.json)

推理与编排在同一台本机运行。实验时系统为 macOS 27.2.1（26B131），arm64。Splash 配置为 INT8 KV、FP32 状态和 96G Metal 预算，同一时间加载一个模型。测试时的电源配置和 harness 版本未记入最终报告。源码与原始评分、遥测证据链接需要原仓库访问权限。

## 1. 概览

三方代码评审按基准任务等权汇总，Qwen4 为 **84.75 / 100**，Flash Next 为 **86.20 / 100**。Flash Next 高 **1.46** 分。

画面对照收录 9 个可视交付的 53 组并排画面，每组附两张原图。

原基准中 Qwen4 得 **750 / 900**，Flash Next 得 **734 / 900**。两边各赢 4 项，数学并列。Qwen4 在复杂网站、2D 动画、Three.js 场景和 Blender 室内设计上得分更高。Flash Next 在四语言算法、工具 SPA、Three.js 游戏和 Unity 游戏上领先。

Qwen4 的 9 项净用时为 **2 小时 45 分 08 秒**，Flash Next 为 **4 小时 24 分 49 秒**。Qwen4 总用时少 **37.6%**，按输出 token 加权的生成速度为 **124.18 对 68.51 tok/s**。Flash Next 的算法、复杂网站和 3D 场景达到墙钟限时，均按落盘产物评分。两边的数学题都触及 32,768 token 的输出上限，`pi` 留下空答卷，因此各得 0 分。这一项无法区分两边的数学解题正确率。

| 运行配置 | Qwen4 | Flash Next |
| --- | --- | --- |
| Splash 实际服务 ID | `qwen4-35b-a3b-q8_0` | `qwen3.8-flash-next-ud-iq4_xs` |
| 量化与本地上下文 | Q8_0，512K | UD-IQ4_XS，256K |
| 推理级别 | `medium` | `medium` |
| 磁盘模型体积 | 47.21 GiB | 89.21 GiB |
| 任务期间主机内存峰值 | 120.30 GiB | 121.59 GiB |
| 任务期间 Splash Metal 内存峰值 | 88.40 GiB | 95.02 GiB |
| 主机 Swap 峰值 | 170.06 MB | 1,698.50 MB |

磁盘体积和上下文来自本地规格。主机内存峰值使用 Active + Wired + Compressed 口径。Metal 峰值取全批任务期间的最大值，包含运行中增长的缓存和分配。 [模型规格](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/specs/model-specs.md)

## 2. 画面对照

每组左侧为 Qwen4，右侧为 Flash Next。网页通过 Thorium 重新打开并截图。Blender 打开两份原始场景并重渲 8 组室内视角。Unity 画面来自两个 macOS 成品的第一关及标题页。并排图按比例缩放，每组附有两张原始 PNG。

### 03 Cron 工作台

**桌面默认画面**

![03 Cron 工作台 桌面默认画面，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/desktop.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/desktop.png)

**调度和碰撞结果**

![03 Cron 工作台 调度和碰撞结果，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop-interaction.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/desktop-interaction.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/desktop-interaction.png)

**主题切换**

![03 Cron 工作台 主题切换，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.png)

**390 px 移动视口**

![03 Cron 工作台 390 px 移动视口，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/mobile.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/mobile.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/mobile.png)

[Qwen4 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/03-spa-tools/app-1-cron-workbench/browser-audit.json) · [Flash Next 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/03-spa-tools/app-1-cron-workbench/browser-audit.json)

### 03 JSON/YAML Diff

**桌面默认画面**

![03 JSON/YAML Diff 桌面默认画面，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/desktop.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/desktop.png)

**结构比较和查询结果**

![03 JSON/YAML Diff 结构比较和查询结果，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop-interaction.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/desktop-interaction.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/desktop-interaction.png)

**主题切换**

![03 JSON/YAML Diff 主题切换，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.png)

**390 px 移动视口**

![03 JSON/YAML Diff 390 px 移动视口，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/mobile.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/mobile.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/mobile.png)

[Qwen4 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/03-spa-tools/app-2-json-schema-diff/browser-audit.json) · [Flash Next 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/03-spa-tools/app-2-json-schema-diff/browser-audit.json)

### 03 Regex Railroad

**桌面默认画面**

![03 Regex Railroad 桌面默认画面，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/desktop.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/desktop.png)

**铁路图、捕获和替换结果**

![03 Regex Railroad 铁路图、捕获和替换结果，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop-interaction.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/desktop-interaction.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/desktop-interaction.png)

**主题切换**

![03 Regex Railroad 主题切换，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.png)

**390 px 移动视口**

![03 Regex Railroad 390 px 移动视口，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/mobile.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/mobile.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/mobile.png)

[Qwen4 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/03-spa-tools/app-3-regex-railroad/browser-audit.json) · [Flash Next 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/03-spa-tools/app-3-regex-railroad/browser-audit.json)

### 04 地铁出行网站

**地图 · 桌面**

![04 地铁出行网站 地图 · 桌面，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-desktop.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/map-desktop.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/map-desktop.png)

**车站 · 桌面**

![04 地铁出行网站 车站 · 桌面，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-desktop.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/stations-desktop.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/stations-desktop.png)

**旅程规划 · 桌面**

![04 地铁出行网站 旅程规划 · 桌面，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-desktop.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/planner-desktop.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/planner-desktop.png)

**运行状态 · 桌面**

![04 地铁出行网站 运行状态 · 桌面，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-desktop.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/ops-desktop.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/ops-desktop.png)

**地图 · 移动**

![04 地铁出行网站 地图 · 移动，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-mobile.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/map-mobile.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/map-mobile.png)

**车站 · 移动**

![04 地铁出行网站 车站 · 移动，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-mobile.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/stations-mobile.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/stations-mobile.png)

**旅程规划 · 移动**

![04 地铁出行网站 旅程规划 · 移动，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-mobile.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/planner-mobile.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/planner-mobile.png)

**运行状态 · 移动**

![04 地铁出行网站 运行状态 · 移动，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-mobile.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/ops-mobile.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/ops-mobile.png)

**车站 · 主题切换**

![04 地铁出行网站 车站 · 主题切换，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-alternate-theme.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/stations-alternate-theme.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/stations-alternate-theme.png)

**旅程规划 · 事件加入前**

![04 地铁出行网站 旅程规划 · 事件加入前，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-before-incident.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/planner-before-incident.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/planner-before-incident.png)

**地图 · 事件加入后**

![04 地铁出行网站 地图 · 事件加入后，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-incident.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/map-incident.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/map-incident.png)

**运行状态 · 事件加入后**

![04 地铁出行网站 运行状态 · 事件加入后，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-incident.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/ops-incident.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/ops-incident.png)

**旅程规划 · 事件加入后**

![04 地铁出行网站 旅程规划 · 事件加入后，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-after-incident.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/04-complex-web-orchestrated/planner-after-incident.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/planner-after-incident.png)

[Qwen4 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/04-complex-web-orchestrated/browser-audit.json) · [Flash Next 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/04-complex-web-orchestrated/browser-audit.json)

### 05 雨夜电车动画

**日落时段**

![05 雨夜电车动画 日落时段，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/golden-hour.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/05-web-2d-animation/golden-hour.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/05-web-2d-animation/golden-hour.png)

**蓝调时段 · 电车经过**

![05 雨夜电车动画 蓝调时段 · 电车经过，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/blue-hour-tram.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/05-web-2d-animation/blue-hour-tram.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/05-web-2d-animation/blue-hour-tram.png)

**午夜**

![05 雨夜电车动画 午夜，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/midnight.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/05-web-2d-animation/midnight.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/05-web-2d-animation/midnight.png)

**午夜 · 折叠控制面板**

![05 雨夜电车动画 午夜 · 折叠控制面板，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/midnight-hud-collapsed.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/05-web-2d-animation/midnight-hud-collapsed.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/05-web-2d-animation/midnight-hud-collapsed.png)

[Qwen4 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/05-web-2d-animation/browser-audit.json) · [Flash Next 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/05-web-2d-animation/browser-audit.json)

### 06 天文图书馆

**机位 1 · 建筑全景**

![06 天文图书馆 机位 1 · 建筑全景，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-1.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-1.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-1.png)

**机位 2 · 天体仪近景**

![06 天文图书馆 机位 2 · 天体仪近景，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-2.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-2.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-2.png)

**机位 3 · 夹层阳台**

![06 天文图书馆 机位 3 · 夹层阳台，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-3.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-3.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-3.png)

**机位 4 · 穹顶和星空**

![06 天文图书馆 机位 4 · 穹顶和星空，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-4.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-4.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-4.png)

**机位 5 · 书桌和望远镜**

![06 天文图书馆 机位 5 · 书桌和望远镜，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-5.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/preset-5.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/preset-5.png)

**暖色灯光**

![06 天文图书馆 暖色灯光，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/warm-lighting.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/warm-lighting.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/warm-lighting.png)

**太阳耀斑灯光**

![06 天文图书馆 太阳耀斑灯光，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/solar-lighting.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/06-web-3d-scene/solar-lighting.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/06-web-3d-scene/solar-lighting.png)

[Qwen4 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/06-web-3d-scene/browser-audit.json) · [Flash Next 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/06-web-3d-scene/browser-audit.json)

### 07 峡谷驾驶游戏

**标题**

![07 峡谷驾驶游戏 标题，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/title.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/title.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/title.png)

**游玩**

![07 峡谷驾驶游戏 游玩，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/gameplay.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/gameplay.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/gameplay.png)

**暂停**

![07 峡谷驾驶游戏 暂停，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/paused.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/paused.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/paused.png)

**结束**

![07 峡谷驾驶游戏 结束，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/game-over.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/game-over.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/game-over.png)

**重开**

![07 峡谷驾驶游戏 重开，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/restart.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/07-threejs-game/restart.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/07-threejs-game/restart.png)

[Qwen4 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen4-35b-q8/07-threejs-game/browser-audit.json) · [Flash Next 截图记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/visual-comparison/captures/qwen38-flash-next-iq4/07-threejs-game/browser-audit.json)

### 08 Blender 室内场景

在 Blender 中按 1920 × 1080 重渲了 8 组室内视角，沿用各自场景的灯光和材质。茶具近景分别对准各自的茶盘，其余 7 组使用相同机位。

**西南角广角**

![08 Blender 室内场景 · 西南角广角，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/01-southwest-wide.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/01-southwest-wide.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/01-southwest-wide.png)

**从窗边回看沙发**

![08 Blender 室内场景 · 从窗边回看沙发，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/02-window-reverse.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/02-window-reverse.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/02-window-reverse.png)

**东南角斜看会客区**

![08 Blender 室内场景 · 东南角斜看会客区，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/03-southeast-diagonal.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/03-southeast-diagonal.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/03-southeast-diagonal.png)

**正看整面书墙**

![08 Blender 室内场景 · 正看整面书墙，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/04-shelving-front.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/04-shelving-front.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/04-shelving-front.png)

**沙发视角看向窗户**

![08 Blender 室内场景 · 沙发视角看向窗户，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/05-sofa-to-window.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/05-sofa-to-window.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/05-sofa-to-window.png)

**茶盘与茶具近景**

![08 Blender 室内场景 · 茶盘与茶具近景，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/06-tea-closeup.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/06-tea-closeup.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/06-tea-closeup.png)

**室内高位俯看家具与地面**

![08 Blender 室内场景 · 室内高位俯看家具与地面，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/07-raised-floor-view.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/07-raised-floor-view.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/07-raised-floor-view.png)

**低机位仰看吊灯与天花**

![08 Blender 室内场景 · 低机位仰看吊灯与天花，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/08-pendant-upward.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen4-35b-q8/08-pendant-upward.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/qwen38-flash-next-iq4/08-pendant-upward.png)

#### Blender 室内场景用户实测 · 2026-12-06

用户对照了两份场景的室内成片，认为整体格局相近，Qwen4 在这项 Blender 测试中表现更好。

- **Qwen4** 的打光效果更好，画面更干净、明亮。
- **Flash Next** 的成片过暗，阳光从不合理的角度射入。部分物品摆放不合理，比如画框嵌进了书架，地板纹理也显得奇怪。

### 09 Unity 弹珠游戏

**标题**

![09 Unity 弹珠游戏 标题，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/title.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/09-unity-game/title.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/09-unity-game/title.png)

**第一关 · 默认镜头**

![09 Unity 弹珠游戏 第一关 · 默认镜头，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/gameplay.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/09-unity-game/gameplay.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/09-unity-game/gameplay.png)

**第一关 · 旋转镜头**

![09 Unity 弹珠游戏 第一关 · 旋转镜头，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/orbit.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/09-unity-game/orbit.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/09-unity-game/orbit.png)

**第一关 · 暂停**

![09 Unity 弹珠游戏 第一关 · 暂停，左 Qwen4，右 Flash Next](../../assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/paused.jpg)

[Qwen4 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen4-35b-q8/09-unity-game/paused.png) · [Flash Next 原图](../../assets/2026-12-06-qwen4-flash-next-splash/captures/qwen38-flash-next-iq4/09-unity-game/paused.png)

## 3. 三方代码评审

每位评审对每份交付按代码质量、逻辑正确性和架构选择分别给出 0–100 分。代码质量关注可读性、错误处理与测试组织。逻辑正确性关注规格、边界条件和算法。架构选择关注职责划分、依赖边界和性能设计。95–100 为出色，85–94 为扎实，70–84 有明显缺口，50–69 有重大问题，50 以下为未完成或严重缺失。

Claude 与 Antigravity 由 Orca 分别启动，收到同一评分说明，独立查阅源码和已有构建测试证据。Codex 曾参与原基准验收，本次独立按上述维度评分。每份评审记录包含源码路径、行号和评分依据。 [Codex](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/review/codex.json) · [Claude Opus 5.5 medium](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/review/claude.json) · [Antigravity Neon high](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/review/neon.json)

### 按基准任务汇总

先对每个维度取三位评审的均值，再等权合并三个维度。02 和 03 先分别等权合并各自的子项目，整体等权合并 8 个有代码的任务。显示分数和差值基于各自未舍入的数值，保留两位小数。

| 任务 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 总均 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 总均 | Qwen4 − Flash Next |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 数学 | — | — | — | — | — | — | — | — | — |
| 02 四语言算法 | 89.00 | 90.92 | 89.42 | 89.78 | 90.25 | 95.33 | 92.83 | 92.81 | −3.03 |
| 03 三个工具 SPA | 82.00 | 76.22 | 81.67 | 79.96 | 87.00 | 81.22 | 89.56 | 85.93 | −5.96 |
| 04 地铁出行网站 | 86.67 | 80.33 | 87.00 | 84.67 | 85.67 | 84.67 | 89.33 | 86.56 | −1.89 |
| 05 雨夜电车动画 | 83.67 | 87.33 | 81.00 | 84.00 | 76.33 | 75.33 | 72.67 | 74.78 | +9.22 |
| 06 天文图书馆 | 89.67 | 90.00 | 91.00 | 90.22 | 85.67 | 84.33 | 89.00 | 86.33 | +3.89 |
| 07 峡谷驾驶游戏 | 82.67 | 72.33 | 82.00 | 79.00 | 91.00 | 85.67 | 93.33 | 90.00 | −11.00 |
| 08 Blender 室内场景 | 88.33 | 91.33 | 88.33 | 89.33 | 83.33 | 83.33 | 83.67 | 83.44 | +5.89 |
| 09 Unity 弹珠游戏 | 84.00 | 72.00 | 87.00 | 81.00 | 90.00 | 88.33 | 91.00 | 89.78 | −8.78 |
| **整体 · 8 项等权** | 85.75 | 82.56 | 85.93 | 84.75 | 86.16 | 84.78 | 87.67 | 86.20 | −1.46 |

### 按项目展开

#### 01 数学

两份答卷均为空，三位评审均标记为不适用。 [Qwen4 答卷](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/answers.md) · [Flash Next 答卷](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/answers.md)

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | — | — | — | — | — | — | — | — |
| Claude Opus 5.5 medium | — | — | — | — | — | — | — | — |
| Antigravity Neon high | — | — | — | — | — | — | — | — |

#### 02-C1 动态最大子段与反转

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 93 | 96 | 94 | 94.33 | 90 | 95 | 94 | 93.00 |
| Claude Opus 5.5 medium | 92 | 95 | 90 | 92.33 | 86 | 95 | 88 | 89.67 |
| Antigravity Neon high | 91 | 94 | 92 | 92.33 | 90 | 95 | 92 | 92.33 |
| **三方均值** | **92.00** | **95.00** | **92.00** | **93.00** | **88.67** | **95.00** | **91.33** | **91.67** |

Qwen4 − Flash Next 为 **+1.33** 分，Qwen4 领先。

#### 02-C2 最小费用最大流

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 91 | 94 | 94 | 93.00 | 94 | 96 | 95 | 95.00 |
| Claude Opus 5.5 medium | 90 | 93 | 89 | 90.67 | 89 | 95 | 90 | 91.33 |
| Antigravity Neon high | 89 | 88 | 90 | 89.00 | 93 | 96 | 94 | 94.33 |
| **三方均值** | **90.00** | **91.67** | **91.00** | **90.89** | **92.00** | **95.67** | **93.00** | **93.56** |

Qwen4 − Flash Next 为 **−2.67** 分，Flash Next 领先。

#### 02-C3 第 k 个不同子串

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 89 | 83 | 87 | 86.33 | 93 | 97 | 96 | 95.33 |
| Claude Opus 5.5 medium | 88 | 92 | 88 | 89.33 | 86 | 94 | 90 | 90.00 |
| Antigravity Neon high | 85 | 81 | 86 | 84.00 | 89 | 94 | 93 | 92.00 |
| **三方均值** | **87.33** | **85.33** | **87.00** | **86.56** | **89.33** | **95.00** | **93.00** | **92.44** |

Qwen4 − Flash Next 为 **−5.89** 分，Flash Next 领先。

#### 02-C4 离线动态图连通

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 90 | 95 | 91 | 92.00 | 93 | 96 | 95 | 94.67 |
| Claude Opus 5.5 medium | 84 | 92 | 87 | 87.67 | 88 | 95 | 92 | 91.67 |
| Antigravity Neon high | 86 | 88 | 85 | 86.33 | 92 | 96 | 95 | 94.33 |
| **三方均值** | **86.67** | **91.67** | **87.67** | **88.67** | **91.00** | **95.67** | **94.00** | **93.56** |

Qwen4 − Flash Next 为 **−4.89** 分，Flash Next 领先。

#### 03 Cron 工作台

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 87 | 79 | 83 | 83.00 | 92 | 82 | 92 | 88.67 |
| Claude Opus 5.5 medium | 79 | 75 | 83 | 79.00 | 82 | 73 | 85 | 80.00 |
| Antigravity Neon high | 82 | 74 | 81 | 79.00 | 88 | 80 | 90 | 86.00 |
| **三方均值** | **82.67** | **76.00** | **82.33** | **80.33** | **87.33** | **78.33** | **89.00** | **84.89** |

Qwen4 − Flash Next 为 **−4.56** 分，Flash Next 领先。

#### 03 JSON/YAML Diff

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 92 | 91 | 92 | 91.67 | 92 | 91 | 93 | 92.00 |
| Claude Opus 5.5 medium | 81 | 83 | 80 | 81.33 | 84 | 81 | 86 | 83.67 |
| Antigravity Neon high | 82 | 76 | 85 | 81.00 | 86 | 79 | 89 | 84.67 |
| **三方均值** | **85.00** | **83.33** | **85.67** | **84.67** | **87.33** | **83.67** | **89.33** | **86.78** |

Qwen4 − Flash Next 为 **−2.11** 分，Flash Next 领先。

#### 03 Regex Railroad

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 84 | 78 | 80 | 80.67 | 91 | 86 | 93 | 90.00 |
| Claude Opus 5.5 medium | 79 | 70 | 77 | 75.33 | 84 | 83 | 87 | 84.67 |
| Antigravity Neon high | 72 | 60 | 74 | 68.67 | 84 | 76 | 91 | 83.67 |
| **三方均值** | **78.33** | **69.33** | **77.00** | **74.89** | **86.33** | **81.67** | **90.33** | **86.11** |

Qwen4 − Flash Next 为 **−11.22** 分，Flash Next 领先。

#### 04 地铁出行网站

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 92 | 91 | 92 | 91.67 | 89 | 83 | 88 | 86.67 |
| Claude Opus 5.5 medium | 86 | 77 | 85 | 82.67 | 77 | 83 | 86 | 82.00 |
| Antigravity Neon high | 82 | 73 | 84 | 79.67 | 91 | 88 | 94 | 91.00 |
| **三方均值** | **86.67** | **80.33** | **87.00** | **84.67** | **85.67** | **84.67** | **89.33** | **86.56** |

Qwen4 − Flash Next 为 **−1.89** 分，Flash Next 领先。

#### 05 雨夜电车动画

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 87 | 93 | 85 | 88.33 | 82 | 87 | 78 | 82.33 |
| Claude Opus 5.5 medium | 80 | 85 | 76 | 80.33 | 73 | 74 | 69 | 72.00 |
| Antigravity Neon high | 84 | 84 | 82 | 83.33 | 74 | 65 | 71 | 70.00 |
| **三方均值** | **83.67** | **87.33** | **81.00** | **84.00** | **76.33** | **75.33** | **72.67** | **74.78** |

Qwen4 − Flash Next 为 **+9.22** 分，Qwen4 领先。

#### 06 天文图书馆

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 93 | 92 | 93 | 92.67 | 91 | 88 | 91 | 90.00 |
| Claude Opus 5.5 medium | 84 | 86 | 85 | 85.00 | 79 | 84 | 86 | 83.00 |
| Antigravity Neon high | 92 | 92 | 95 | 93.00 | 87 | 81 | 90 | 86.00 |
| **三方均值** | **89.67** | **90.00** | **91.00** | **90.22** | **85.67** | **84.33** | **89.00** | **86.33** |

Qwen4 − Flash Next 为 **+3.89** 分，Qwen4 领先。

#### 07 峡谷驾驶游戏

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 89 | 90 | 87 | 88.67 | 94 | 93 | 95 | 94.00 |
| Claude Opus 5.5 medium | 81 | 79 | 75 | 78.33 | 88 | 86 | 90 | 88.00 |
| Antigravity Neon high | 78 | 48 | 84 | 70.00 | 91 | 78 | 95 | 88.00 |
| **三方均值** | **82.67** | **72.33** | **82.00** | **79.00** | **91.00** | **85.67** | **93.33** | **90.00** |

Qwen4 − Flash Next 为 **−11.00** 分，Flash Next 领先。

#### 08 Blender 室内场景

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 89 | 94 | 88 | 90.33 | 88 | 93 | 88 | 89.67 |
| Claude Opus 5.5 medium | 84 | 86 | 84 | 84.67 | 82 | 79 | 82 | 81.00 |
| Antigravity Neon high | 92 | 94 | 93 | 93.00 | 80 | 78 | 81 | 79.67 |
| **三方均值** | **88.33** | **91.33** | **88.33** | **89.33** | **83.33** | **83.33** | **83.67** | **83.44** |

Qwen4 − Flash Next 为 **+5.89** 分，Qwen4 领先。

#### 09 Unity 弹珠游戏

| 评审 | Qwen4 代码 | Qwen4 逻辑 | Qwen4 架构 | Qwen4 均分 | Flash Next 代码 | Flash Next 逻辑 | Flash Next 架构 | Flash Next 均分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex | 93 | 76 | 93 | 87.33 | 95 | 94 | 95 | 94.67 |
| Claude Opus 5.5 medium | 81 | 82 | 86 | 83.00 | 86 | 85 | 87 | 86.00 |
| Antigravity Neon high | 78 | 58 | 82 | 72.67 | 89 | 86 | 91 | 88.67 |
| **三方均值** | **84.00** | **72.00** | **87.00** | **81.00** | **90.00** | **88.33** | **91.00** | **89.78** |

Qwen4 − Flash Next 为 **−8.78** 分，Flash Next 领先。

## 4. 原基准评分

每项满分 100。表中分数链接到评分明细，独立测试使用同一套评分规则与交互。墙钟超时的三项保留超时标记，按现有交付物给分。 [评分规则](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/eval/RUBRIC.md) · [执行流程](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/WORKFLOW.md)

| 任务 | Harness | Qwen4 | Flash Next | Qwen4 − Flash Next | 领先 |
| --- | --- | ---: | ---: | ---: | --- |
| 01 数学 | `pi` 无工具 | [0](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/_eval/grade.json) | [0](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/_eval/grade.json) | 0 | 并列 |
| 02 四语言算法 | `dsh` | [97](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_eval/grade.json) | [100](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_eval/grade.json) | −3 | Flash Next |
| 03 三个工具 SPA | `pi` | [91](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/03-spa-tools/_eval/grade.json) | [94](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/03-spa-tools/_eval/grade.json) | −3 | Flash Next |
| 04 多代理复杂网站 | `dsh` | [94](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_eval/grade.json) | [86](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_eval/grade.json) | +8 | Qwen4 |
| 05 2D 电车动画 | `pi` | [94](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/05-web-2d-animation/_eval/grade.json) | [89](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/05-web-2d-animation/_eval/grade.json) | +5 | Qwen4 |
| 06 Three.js 天文场景 | `dsh` | [93](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/06-web-3d-scene/_eval/grade.json) | [87](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/06-web-3d-scene/_eval/grade.json) | +6 | Qwen4 |
| 07 Three.js 峡谷游戏 | `pi` | [93](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/07-threejs-game/_eval/grade.json) | [96](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/07-threejs-game/_eval/grade.json) | −3 | Flash Next |
| 08 Blender 室内设计 | `dsh` | [92](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/08-blender-interior/_eval/grade.json) | [84](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/08-blender-interior/_eval/grade.json) | +8 | Qwen4 |
| 09 Unity 弹珠游戏 | `pi` | [96](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_eval/grade.json) | [98](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_eval/grade.json) | −2 | Flash Next |
| **总分** | **5 项 pi / 4 项 dsh** | **750 / 900** | **734 / 900** | **+16** | **Qwen4** |

02 的官方验证器在两边均通过 13 个 oracle 用例。 [Qwen4 验证](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_eval-coding.json) · [Flash Next 验证](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_eval-coding.json)

04 的委派日志分别记录 11 和 6 个子代理。两批子代理均继承各自主代理的 Splash 模型 ID 与 medium 配置。 [Qwen4 编排审计](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_eval/orchestration-audit.json) · [Flash Next 编排审计](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_eval/orchestration-audit.json)

09 的 EditMode / PlayMode 测试分别为 Qwen4 的 8/8、5/5 和 Flash Next 的 12/12、9/9。 [Qwen4 构建和测试](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_eval/artifact-audit.json) · [Flash Next 构建和测试](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_eval/artifact-audit.json)

## 5. 性能遥测

18 次运行均有 CPU、GPU、内存、预填充速率、生成速率和 TTFT 记录。两批各串行运行 9 项，共有 **23,255 条主机样本**、**1,732 条完成请求**。预填充以未缓存输入 token 除以 Splash 的 `own prefill` 用时。生成速率以总输出 token 除以各请求的推理生成时间之和。TTFT 和生成速率取自 Splash 请求日志，并包含多代理任务的子代理请求。跨任务汇总会受模型生成量、缓存比例和代理并发影响。

采样器目标间隔为 1.0 秒。实际每题样本间隔中位数为 Qwen4 **1.09 秒**、Flash Next **1.09–1.15 秒**，最长样本间隔分别为 **1.30 秒**和 **1.72 秒**。主机利用率包含同机任务和测试模型自行执行构建、渲染的资源消耗。表中的 Metal 峰值为 Splash 进程报告的高水位，可能延续自前一项。

用户在 Qwen4 第 06 项进行中暂停了每 10 分钟调用 Splash 的 Cron。暂停后未再观察到对应短请求模式。原始日志保留所有请求，敏感性检查按可识别的请求特征复算。Qwen4 复算后生成加权速率保留两位小数仍是 **124.18 tok/s**，平均 TTFT 增加 **13.38 ms**。过滤可以修正请求统计，运行中已经发生的资源竞争保留在原始观测里。

### 推理吞吐、延迟与用时

| 题 | 模型 | 预填充加权 / 冷（tok/s） | 预填充 p50 / 最大 | 生成加权（tok/s） | 生成 p50 / p95 / 最大 | tok/cycle | TTFT 首条（ms） | TTFT 冷均值 | TTFT 均值 / p50 / p95 / 最大 | 用时（s） |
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

### 主机与 Splash 资源

| 题 | 模型 | CPU 均 / p95 / 最大（%） | Splash CPU 均 / 最大（%） | GPU 均 / p95 / 最大（%） | Renderer 均值（%） | Tiler 均值（%） | 主机 RAM 均 / 最大（GiB） | 主机 RAM 均 / 最大（%） | 主机非空闲 RAM 峰值（GiB） | Swap 峰值（MB） | Splash RSS 峰值（GiB） | Splash Metal 均 / 峰值（GiB） |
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

### 请求、Token 与采样证据

| 题 | 模型 | 请求总数 / 冷请求数 | 输入 / 缓存 / 输出 tokens | 样本数 | 样本间隔中位数 / 最大（s） | 原始记录 |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Qwen4 | 1 / 1 | 1,563 / 0 / 32,768 | 131 | 1.09 / 1.11 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/01-math/_meta/perf-timeseries.jsonl) |
| 01 | Flash Next | 1 / 1 | 1,551 / 0 / 32,768 | 299 | 1.09 / 1.29 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/01-math/_meta/perf-timeseries.jsonl) |
| 02 | Qwen4 | 143 / 2 | 8,023,331 / 7,959,616 / 232,925 | 1,042 | 1.09 / 1.17 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/02-coding/_meta/perf-timeseries.jsonl) |
| 02 | Flash Next | 89 / 1 | 3,677,614 / 3,572,512 / 111,222 | 1,892 | 1.09 / 1.58 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/02-coding/_meta/perf-timeseries.jsonl) |
| 03 | Qwen4 | 114 / 1 | 10,683,445 / 10,621,120 / 136,861 | 945 | 1.09 / 1.11 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/03-spa-tools/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/03-spa-tools/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/03-spa-tools/_meta/perf-timeseries.jsonl) |
| 03 | Flash Next | 115 / 1 | 10,317,238 / 10,267,936 / 117,700 | 1,190 | 1.15 / 1.64 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/03-spa-tools/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/03-spa-tools/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/03-spa-tools/_meta/perf-timeseries.jsonl) |
| 04 | Qwen4 | 265 / 0 | 13,062,514 / 12,751,008 / 483,505 | 1,983 | 1.09 / 1.30 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/04-complex-web-orchestrated/_meta/perf-timeseries.jsonl) |
| 04 | Flash Next | 193 / 0 | 11,577,685 / 11,307,488 / 398,501 | 3,191 | 1.10 / 1.59 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/04-complex-web-orchestrated/_meta/perf-timeseries.jsonl) |
| 05 | Qwen4 | 26 / 0 | 1,309,062 / 1,290,880 / 54,885 | 342 | 1.09 / 1.12 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/05-web-2d-animation/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/05-web-2d-animation/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/05-web-2d-animation/_meta/perf-timeseries.jsonl) |
| 05 | Flash Next | 20 / 0 | 1,029,810 / 985,152 / 44,127 | 560 | 1.14 / 1.48 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/05-web-2d-animation/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/05-web-2d-animation/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/05-web-2d-animation/_meta/perf-timeseries.jsonl) |
| 06 | Qwen4 | 108 / 1 | 19,632,549 / 19,368,640 / 240,896 | 2,288 | 1.09 / 1.27 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/06-web-3d-scene/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/06-web-3d-scene/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/06-web-3d-scene/_meta/perf-timeseries.jsonl) |
| 06 | Flash Next | 96 / 0 | 8,341,236 / 8,139,968 / 140,498 | 2,429 | 1.09 / 1.72 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/06-web-3d-scene/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/06-web-3d-scene/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/06-web-3d-scene/_meta/perf-timeseries.jsonl) |
| 07 | Qwen4 | 53 / 0 | 3,804,073 / 3,787,936 / 88,332 | 547 | 1.09 / 1.16 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/07-threejs-game/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/07-threejs-game/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/07-threejs-game/_meta/perf-timeseries.jsonl) |
| 07 | Flash Next | 134 / 0 | 16,494,380 / 16,430,272 / 176,987 | 1,949 | 1.09 / 1.60 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/07-threejs-game/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/07-threejs-game/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/07-threejs-game/_meta/perf-timeseries.jsonl) |
| 08 | Qwen4 | 88 / 0 | 11,139,963 / 11,053,088 / 144,374 | 1,147 | 1.09 / 1.26 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/08-blender-interior/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/08-blender-interior/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/08-blender-interior/_meta/perf-timeseries.jsonl) |
| 08 | Flash Next | 74 / 0 | 7,059,311 / 7,017,536 / 106,008 | 1,370 | 1.10 / 1.64 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/08-blender-interior/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/08-blender-interior/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/08-blender-interior/_meta/perf-timeseries.jsonl) |
| 09 | Qwen4 | 62 / 0 | 4,431,772 / 4,393,984 / 76,446 | 654 | 1.09 / 1.26 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen4-35b-q8/09-unity-game/_meta/perf-timeseries.jsonl) |
| 09 | Flash Next | 150 / 0 | 14,016,140 / 13,962,592 / 106,069 | 1,296 | 1.09 / 1.24 | [汇总](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_meta/perf-summary.json) · [请求](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_meta/splash-requests.jsonl) · [采样](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs/qwen38-flash-next-iq4/09-unity-game/_meta/perf-timeseries.jsonl) |

### 跨任务汇总

| 模型 | 题数 | 总用时（s） | 请求数 | 输出 tokens | 加权预填充（tok/s） | 冷请求加权预填充（tok/s） | 加权生成（tok/s） | TTFT 均值（ms） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen4 | 9 | 9,908 | 860 | 1,490,992 | 2,403.37 | 2,820.41 | 124.18 | 1,098.79 |
| Flash Next | 9 | 15,889 | 872 | 1,233,880 | 986.99 | 1,734.05 | 68.51 | 1,424.07 |

### 疑似后台请求敏感性检查

排除日志中关闭 thinking 且输入/输出为 954/2 或 1,278/12 tokens 的重复请求后重新计算。调用来源未经独立验证，主表与原始遥测保留全部请求。

| 模型 | 排除请求数 | 预填充原始 / 调整（tok/s） | 生成原始 / 调整（tok/s） | TTFT 均值原始 / 调整（ms） |
| --- | --- | --- | --- | --- |
| Qwen4 | 13 | 2,403.37 / 2,404.56 | 124.18 / 124.18 | 1,098.79 / 1,112.17 |
| Flash Next | 0 | 986.99 / 986.99 | 68.51 / 68.51 | 1,424.07 / 1,424.07 |

原基准每个模型每题运行一次，顺序为 Qwen4 在先。结果适用于表列机器、量化、上下文上限和任务配置。 [任务定义](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/tasks/README.md) · [原始记录](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/tree/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/runs)

## 6. 综合总结

**Qwen4 在本轮拿到了更高的基准总分，也更快完成了整套任务。Flash Next 的代码评审均分更高，Unity 实玩也更完整。** 两款模型的优势落在不同任务上，峡谷驾驶尤其说明代码得分与实际可玩性需要分别判断。

### 跑分和速度

原基准 Qwen4 **750 / 900**，Flash Next **734 / 900**。两边各领先 4 项，数学同为 0 分。两份数学答卷都因 32,768 token 输出上限而留空，这一项无法区分解题能力。9 项净用时分别为 **2 小时 45 分 08 秒**和 **4 小时 24 分 49 秒**，Qwen4 少用 **37.6%**。加权生成速度为 **124.18 对 68.51 tok/s**，Splash Metal 峰值为 **88.40 对 95.02 GiB**。Flash Next 在四语言算法、复杂网站和天文图书馆 3 项触及墙钟限时，按当时落盘成果评分。

### 三方代码评审

按 8 个有代码的任务等权汇总，三位评审都给 Flash Next 更高的架构分和代码评审总均分。分差因评审而异。

| 评审 | Qwen4 架构 | Flash Next 架构 | Qwen4 总均分 | Flash Next 总均分 |
| --- | ---: | ---: | ---: | ---: |
| Codex | 89.31 | 90.33 | 89.44 | 90.26 |
| Claude Opus 5.5 medium | 82.44 | 84.50 | 82.82 | 83.18 |
| Antigravity Neon high | 86.03 | 88.19 | 81.98 | 85.17 |
| **三方均值** | **85.93** | **87.67** | **84.75** | **86.20** |

Flash Next 的代码优势较集中在工具 SPA、峡谷驾驶和 Unity。Qwen4 在雨夜电车、天文图书馆和 Blender 的代码评审均领先。复杂网站也体现了评分口径的差异，Qwen4 的原基准分是 **94 对 86**，Flash Next 的代码均分略高，为 **86.56 对 84.67**。

### 用户实测怎样影响判断

- **雨夜电车**的优势分开。用户认为 Qwen4 的风雨更细致逼真，积水反光一般。Flash Next 的灯笼、建筑、倒影和车体更好，风雨效果明显偏弱。
- **天文图书馆**中，用户更喜欢 Qwen4 的整体 UI，鼠标拖拽也正常，但所有 Vantage 按钮的镜头调度均有误。Flash Next 的机位按钮正常，首屏比例需要调整窗口才能恢复，鼠标无法拖拽。
- **峡谷驾驶**的实玩结论与评分方向相反。Flash Next 的原基准为 **96 对 93**，代码均分为 **90.00 对 79.00**。用户实际试玩时，Qwen4 的体验基本完整，只有画面略简单和道具触碰判定偏差。Flash Next 画面稍复杂，但地面贴图和障碍物位置判定问题阻断了正常游玩。
- **Blender 室内场景**的结果最一致。原基准、代码评审和用户观感都偏向 Qwen4。两边格局相近，用户认为 Qwen4 打光更好、画面更干净明亮。Flash Next 偏暗，阳光入射角不合理，画框嵌进书架，地板纹理也显得奇怪。
- **Unity 弹珠游戏**中，原基准和代码评审均偏向 Flash Next，用户实玩也给它**及格**。它能正常换关，UI 覆盖和移动操控仍有问题。Qwen4 虽然在原基准拿到 **96 分**，点击 **Next Stage** 后第二关仍被 **Stage Clear!** 界面挡住，用户给出**不及格**。 [Qwen4 Unity 换关实测原图](../../assets/2026-12-06-qwen4-flash-next-splash/evidence/09-unity-game/qwen4-stage-2-overlay.png)

本轮在这台 M5 Max 上，Qwen4 的优势是交付速度、原基准总分、峡谷驾驶的实玩完成度和 Blender 成片。Flash Next 在算法、工具 SPA 的代码评分及 Unity 换关体验上更有优势。各题各跑一次，Qwen4 先跑，两边量化和上下文配置不同。这些结论适用于本轮实测，尤其是两款游戏，人工通过与否取决于核心流程能否继续。
