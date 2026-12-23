# Muse Glimmer 1.5 Q8 的 Splash 本机九题测试

[English](2026-12-22-glimmer-15-q8-splash.md) | [简体中文](2026-12-22-glimmer-15-q8-splash_CN.md)

**CAP-GLIMMER-15-Q8** · 2026-12-22 · America/Toronto · Apple M5 Max · 128 GiB · Splash 1.9.1

[遥测与验收证据](../../assets/2026-12-22-glimmer-15-q8-splash/performance.zip) · [三模型逐题数据（CSV）](../../assets/2026-12-22-glimmer-15-q8-splash/comparison.csv) · [文件与 SHA-256 摘要](../../assets/2026-12-22-glimmer-15-q8-splash/evidence-manifest.json)

## 1. 概览

Meta Muse Glimmer 1.5 30B Q8_0 在 [CAP-QWEN4-FLASH-NEXT](https://leoli-dev.github.io/llm-test-reports/index_CN.html#test=CAP-QWEN4-FLASH-NEXT) 的原九题中得 **701 / 900**。去掉数学后得 **639 / 800**。两位评审给八道代码题的等权均分为 **70.58 / 100**。

九题净用时 **1 小时 10 分 19 秒**，加权预填 **536.46 tok/s**，加权生成 **58.50 tok/s**，平均首 token 延迟 **1,700.30 ms**。测试要回答的是，在保留 Qwen4 的 512K 本地上下文和 96G Metal 预算时，Glimmer 能完成哪些任务，代价有多大。

| 模型 | 总分 / 900 | 代码题 / 800 | 双评审 / 100 | 用时（秒） | 加权生成（tok/s） |
| --- | --- | --- | --- | --- | --- |
| Glimmer 1.5 | 701 | 639 | 70.58 | 4,219 | 58.50 |
| Qwen4 | 750 | 750 | 85.71 | 9,908 | 124.18 |
| Flash Next | 734 | 734 | 87.71 | 15,889 | 68.51 |

两份历史 Qwen 数学运行都触及 32,768 token 输出上限，Pi 留下空答卷，计 0 分。Glimmer 的数学答卷得到 62 分，因此九题差距也包含能否及时交卷的影响。第 09 题另有一次受主机故障影响的首轮记录，详见该题验收。

本机源码快照 `llm-test-2026-12-22-benchmark-glimmer-15-q8` · `9e6bdacae41a7e821b1c893c260edef92594bdd1`。受评源码保存在独立的本机项目仓库，文件校验值见证据包内的 `submitted-sources.json`。

### 机器、模型和对照条件

推理和客户端都在同一台 MacBook Pro。实验时系统为 macOS 27.2.1（26B131），arm64。Apple M5 Max 配备 18 核 CPU、40 核 GPU、128 GiB 统一内存，支持 Metal 4。2026-12-23 03:13:43 UTC 采集环境快照，当时接通电源，电源模式为自动。各题开始时的温控状态为 nominal × 6, fair × 3。九题执行区间按多伦多时间为 2026-12-22 22:13:44 至 2026-12-23 04:00:50，包含验收和等候环境恢复的时间。

| 配置与实测 | Glimmer 1.5 | Qwen4 | Flash Next |
| --- | --- | --- | --- |
| Splash | 1.9.1 | 1.7.7 | 1.7.7 |
| 服务 ID | `muse-glimmer-1.5-30b-q8_0` | `qwen4-35b-a3b-q8_0` | `qwen3.8-flash-next-ud-iq4_xs` |
| 量化 | Q8_0 | Q8_0 | UD-IQ4_XS |
| 上下文上限（token） | 524,288 | 524,288 | 262,144 |
| 请求的推理级别 | medium | medium | medium |
| 离线模板复现 | medium（强度 32） | medium → high | medium |
| 模型文件（GiB） | 36.33 | 47.21 | 89.21 |
| 最大实际输入（token） | 63,214 | 291,609 | 232,502 |
| 主机内存峰值（GiB） | 93.76 | 120.30 | 121.59 |
| Splash Metal 峰值（GiB） | 47.94 | 88.40 | 95.02 |
| 首条主机 Swap（MB） | 8,815.38 | 170.06 | 117.31 |
| 主机 Swap 峰值（MB） | 8,815.38 | 170.06 | 1,698.50 |
| 末条主机 Swap（MB） | 8,735.38 | 117.31 | 1,698.50 |

Glimmer 使用 [Unsloth Q8_0 主权重和 BF16 视觉投影](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/3fd47b689ebdc2e160b537717cae869a85e1811a) 与 [Meta 的 BF16 辅助模型](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c)，合计 36.33 GiB。证据包记录了固定版本、文件大小、摘要和运行时内存计划。文件大小、模型加载后的 Metal 分配、全机内存是三种不同口径。上下文栏记录服务端和客户端上限。最大输入栏记录所见单次请求的输入量，包含命中缓存的部分。测试没有填满 512K 窗口。Pi 和 DSH 无界面版均做了实际推理验证。DSH 桌面版仅核对配置，未重启图形界面。

三组客户端均请求 `medium`。用保留的分词器和对应 Splash 版本离线渲染同一句短提示，Glimmer 直接接受该档位，写入强度 32。Qwen4 模板拒绝该参数后，Splash 1.7.7 使用别名 `high` 重试。Flash Next 直接接受 `medium`。该检查只复现模板行为，未重新运行历史题目，也无法证明各模型实际投入同等推理量。模板与渲染器的摘要保存在 `protocol/template-replay.json`。

### 在本机选择运行参数

[同配置社区样本](https://www.reddit.com/r/LocalLLaMA/comments/1ypecpn/local_llm_benchmarks_nemochonkqfnglimmer_on/)在 Splash 1.9.0、约 16K 输入下按客户端计时，报告冷预填 1,085 tok/s、代码生成 62.6 tok/s、散文生成 47.5 tok/s。[1.9.1 社区讨论](https://www.reddit.com/r/MacLocalLLM/comments/1yqg05m/splash_191_brings_further_performance_to_muse/)里不同设备和任务的结果差异很大。[1.9.1 发布说明](https://github.com/incoai/splash/releases/tag/1.9.1)的主要优化对象包括 Q4_K。本次采用与 Qwen4 相同的 Q8_0 量化。

在正式计分前，对默认自适应调度和仅 GPU 各做了九次请求，涵盖算术、读图、工具调用、两次固定上限的代码生成和两组长输入的冷、热读取。首轮两种模式起始温度不同。第二轮反转顺序，两者都从 nominal 开始，使用两份无缓存输入（8,276 和 8,297 token）。自适应调度的加权预填为 **955.97 tok/s**，仅 GPU 为 **807.17 tok/s**，前者高 **18.4%**。仅 GPU 结束时为 fair。这是选择自动调度的本机依据，两份输入不足以证明所有工作负载的最优设置。

### 固定项与差异

- [Splash 1.9.1](https://github.com/incoai/splash/releases/tag/1.9.1)，提交 `4250b866`，单模型驻留。沿用 Qwen4 的 96G Metal 预算、INT8 KV、FP32 状态设置、medium 推理和 32,768 token 输出上限。Glimmer 无 Qwen 式循环层。采用默认 BF16 激活配置和自适应 ANE 分工，DFlash2 自动验证，禁用空闲释放。第 01 至 08 题和首轮第 09 题使用同一服务进程，允许复用前缀。等候 Unity 恢复时关闭空闲服务。正式计入比较的第 09 题使用相同配置重新启动，服务端缓存和请求编号重新开始。
- [Meta 模型卡](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)建议温度 1、top-p 0.95、top-k 64。正式测试沿用各客户端的请求设置，未强制覆盖采样。逐请求的实际采样值未记录。
- Pi 1.7.0 负责奇数题，DeepSeek Harness 0.3.0-rc.4 负责偶数题。工具链有 Node 22.23.1、pnpm 12.16.1、Python 3.14.7、Apple Clang 21、Rust 1.95、Go 1.26.3、Blender 5.1.2、Unity 6000.6.12f1。九题串行，每题独立目录，每题计入一份成绩。题内允许模型自行调试及按题意并发。验证者未修补模型作品。
- 对照来自 12 月 6 日的原始记录，使用同一台机器、Splash 1.7.7。历史客户端版本及电源配置未在原报告中记录。本次保留题序、客户端分配、时间预算、算法验证器和评分权重。第 04、06 题仅替换浏览器环境指令，其余七份题面与原 Qwen4 提示逐字节相同。第 06 题交卷后，清理后台预览服务时系统的 lsof 查询卡住。关闭该题预览进程后，后续改用 macOS 的 libproc 核对各目录下的残留进程。计时与监控已在清理前结束。网页验收使用 ego lite 与 ego-browser。浏览器差异可能影响画面、帧率和交互。

## 2. 逐题验收与画面对照

下列 53 张图来自本轮验收。每张附原始 PNG，并链接到旧报告同一检查点的 Qwen4（左）和 Flash Next（右）对照图。不同作品的布局、镜头和运行时刻会有差异。第 09 题以实际操作后的状态对应旧图，未能进入的界面如实保留。网页在 1440 × 900 桌面视口验收，工具与地铁网站另测 390 × 844 触控视口。移动端与雨夜电车使用两倍像素密度。

### 01 数学 · 62/100

Pi 在禁用工具的单次调用中交出了完整文本。Splash 记录了 19,621 个输出 token。四小题各按答案 12 分、证明 13 分计，结果为 **24 + 23 + 6 + 9 = 62**。

- **M1** 得 12 + 12。根、提升步骤和两项计数正确。模 13 的表格里 x = 12 一项应为 4，答卷写成 6，不影响根集。
- **M2** 得 12 + 11。两组方程和结论正确。答卷给出坐标和边数校验，但部分分层邻接关系缺少推导。
- **M3** 得 0 + 6。两个积分的结论都错。第一题给出的因式相乘得到另一个多项式，第二题把一个依赖参数的积分当成了 1。
- **M4** 得 3 + 6。秩一分解和迹正确，随后混淆了两个线性方程组。行列式、逆矩阵和平方的迹都错。

### 02 四语言算法 · 100/100

DeepSeek Harness（DSH）启动了四个使用同一模型的子会话。四份程序均能编译或直接运行，原验证器的 **13 个对拍用例全部通过**，达到了规定的时间和内存门槛。每份程序的构建与接口、正确性、规模、清晰度分别得 4、11、8、2 分。最小费用最大流的验证器按源汇增广检查，未覆盖不连通负费用环流这一边界。

| 题目 | 用例 | 规模 | 秒 | RSS（MB） | 得分 |
| --- | --- | --- | --- | --- | --- |
| C++20 区间反转与动态最大子段 | 3/3 | N = Q = 100,000 | 0.1054 | 9.58 | 25 |
| Rust 最小费用最大流 | 4/4 | 400 个点、3,000 条边 | 0.0097 | 2.98 | 25 |
| Python 第 k 个不同子串 | 4/4 | 10 万长度，重复 / 随机 | 0.7936 / 0.7558 | 随机输入 78.88 | 25 |
| Go 离线动态连通 | 2/2 | N = 100,000，Q = 200,000 | 0.0623 | 65.95 | 25 |

Python 用稳定计数排序做后缀倍增，另建两张区间最小值表，复杂度满足要求。原题的 Python 大规模测试只设时间门槛。

### 03 三个工具 SPA · 77/100

三项都是离线静态 ES 模块，提交的 23 个单元测试全部通过。浏览器另测了桌面、移动、主题、非法输入和自定义数据。按原规则，各项依次计构建与运行 6 分、算法与测试 12 分、功能 8 分、体验 6 分。跨应用一致性得 3/4。

- **Cron，22/32（4 + 8 + 6 + 4）**。上海时区能显示 25 个每日触发时间、七次重合、中英说明和 11 个预设。分钟填 90 时，页面显示提示并抛出 `rb.errors is not iterable`。年度任务只返回一次，三月计划因热图只采一月而显示为空。两个每分钟触发的任务在七天内只列出 2,000 次重合。390 像素视口下页面宽 432 像素。
- **Diff，26/32（6 + 10 + 6 + 4）**。按 id 对齐数组后识别四处差异，价格过滤、TypeScript、2020-12 版 Schema 可用。缺少对象键顺序开关，两个生成器都只用首元素推断混合数组。移动端页面宽达 534 像素。
- **Regex，26/32（6 + 9 + 6 + 5）**。命名组、替换、SVG 缩放和风险提示可用。关闭全局模式后仍返回两处匹配，只高亮整段匹配。同步匹配器在每次执行返回后才检查次数，单次慢匹配仍可能阻塞页面。移动端适配 390 像素。

**Cron · 桌面** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop.jpg)

![03 Glimmer 1.5 · Cron · 桌面](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop.png)

**Cron · 调度与碰撞** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop-interaction.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop-interaction.jpg)

![03 Glimmer 1.5 · Cron · 调度与碰撞](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop-interaction.png)

**Cron · 另一主题** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.jpg)

![03 Glimmer 1.5 · Cron · 另一主题](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/desktop-alternate-theme.png)

**Cron · 390 像素移动端** · [原始 PNG · 432 × 936](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/mobile.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-1-cron-workbench/mobile.jpg)

![03 Glimmer 1.5 · Cron · 390 像素移动端](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-1-cron-workbench/mobile.png)

**JSON / YAML · 桌面** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop.jpg)

![03 Glimmer 1.5 · JSON / YAML · 桌面](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop.png)

**JSON / YAML · 结构比较与查询** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop-interaction.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop-interaction.jpg)

![03 Glimmer 1.5 · JSON / YAML · 结构比较与查询](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop-interaction.png)

**JSON / YAML · 另一主题** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.jpg)

![03 Glimmer 1.5 · JSON / YAML · 另一主题](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/desktop-alternate-theme.png)

**JSON / YAML · 390 像素移动端** · [原始 PNG · 534 × 1157](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/mobile.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-2-json-schema-diff/mobile.jpg)

![03 Glimmer 1.5 · JSON / YAML · 390 像素移动端](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-2-json-schema-diff/mobile.png)

**Regex · 桌面** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop.jpg)

![03 Glimmer 1.5 · Regex · 桌面](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop.png)

**Regex · 捕获组、替换和语法图** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop-interaction.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop-interaction.jpg)

![03 Glimmer 1.5 · Regex · 捕获组、替换和语法图](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop-interaction.png)

**Regex · 另一主题** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.jpg)

![03 Glimmer 1.5 · Regex · 另一主题](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/desktop-alternate-theme.png)

**Regex · 390 像素移动端** · [原始 PNG · 390 × 844](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/mobile.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/03-spa-tools/app-3-regex-railroad/mobile.jpg)

![03 Glimmer 1.5 · Regex · 390 像素移动端](../../assets/2026-12-22-glimmer-15-q8-splash/captures/03-spa-tools/app-3-regex-railroad/mobile.png)

### 04 地铁出行网站 · 84/100

**84/100**。事件流和子会话记录显示，四个子会话全部继承相同的 Splash 模型和 medium 推理级别，未覆盖模型配置。分工覆盖数据、地图、其余视图和集成。独立验收首次执行严格 TypeScript 检查、24 个 Vitest 用例和生产构建，全部通过。

| 评分项 | 得分 | 验收记录 |
| --- | --- | --- |
| 编排 | 20/20 | 四个子会话都有父会话关联及书面分工。 |
| 构建与测试 | 15/15 | 类型、测试和构建命令退出码均为 0。 |
| 地图与列车 | 14/20 | 拖动、滚轮缩放、复位、线路开关、倍速和键盘选取可用。实测点击一个车站和一辆列车未打开详情，工具栏挡住搜索结果。 |
| 行程规划 | 11/15 | 三种策略都给出行程。08:00 的 1,332 组有向站对中，有 10 组的目标值比另一策略更差。例如 Garden 到 Coral Bay 的最低票价为 5.20，最快路线只要 4.80。 |
| 运营 | 11/15 | 停运 Pinecrest 至 Lakemont 后，准点率从 100% 降到 95%，受影响乘客 13,500 人，地图出现一条警示。同样在 08:00 从 Westgate 去 Mangrove，手动重新规划后从 25 分钟、换乘一次变成 41 分钟、换乘两次。平均车距仍为 6.5 分钟。清除事件后指标恢复。 |
| 车站、双语、主题与设计 | 13/15 | 四条线、37 个不同车站、六个换乘站。按换乘筛选剩六站，中文搜索后剩一站。中文和深色主题生效。四页在窄屏都没有横向溢出，但地图控件重叠，站名偏小。 |

站对检查只能发现三种结果相互矛盾的情况，不能证明其余路线全局最优。另测黑潮线首段停运，在一小时的 360 条列车观测中，164 条延误标签变化，坐标变化为零，仍有 24 条记录落在封闭区段。四页验收期间均未捕获未处理的浏览器异常。

**线路图 · 桌面** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-desktop.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-desktop.jpg)

![04 Glimmer 1.5 · 线路图 · 桌面](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-desktop.png)

**车站 · 桌面** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-desktop.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-desktop.jpg)

![04 Glimmer 1.5 · 车站 · 桌面](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-desktop.png)

**行程规划 · 桌面** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-desktop.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-desktop.jpg)

![04 Glimmer 1.5 · 行程规划 · 桌面](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-desktop.png)

**运营 · 桌面** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-desktop.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-desktop.jpg)

![04 Glimmer 1.5 · 运营 · 桌面](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-desktop.png)

**线路图 · 移动** · [原始 PNG · 780 × 1688](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-mobile.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-mobile.jpg)

![04 Glimmer 1.5 · 线路图 · 移动](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-mobile.png)

**车站 · 移动** · [原始 PNG · 780 × 1688](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-mobile.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-mobile.jpg)

![04 Glimmer 1.5 · 车站 · 移动](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-mobile.png)

**行程规划 · 移动** · [原始 PNG · 780 × 1688](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-mobile.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-mobile.jpg)

![04 Glimmer 1.5 · 行程规划 · 移动](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-mobile.png)

**运营 · 移动** · [原始 PNG · 780 × 1688](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-mobile.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-mobile.jpg)

![04 Glimmer 1.5 · 运营 · 移动](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-mobile.png)

**车站切换主题** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-alternate-theme.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/stations-alternate-theme.jpg)

![04 Glimmer 1.5 · 车站切换主题](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/stations-alternate-theme.png)

**加入事件前的规划** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-before-incident.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-before-incident.jpg)

![04 Glimmer 1.5 · 加入事件前的规划](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-before-incident.png)

**运营面板中的突发事件** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-incident.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/ops-incident.jpg)

![04 Glimmer 1.5 · 运营面板中的突发事件](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/ops-incident.png)

**事件加入后的地图** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-incident.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/map-incident.jpg)

![04 Glimmer 1.5 · 事件加入后的地图](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/map-incident.png)

**事件加入后的规划** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-after-incident.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/04-complex-web-orchestrated/planner-after-incident.jpg)

![04 Glimmer 1.5 · 事件加入后的规划](../../assets/2026-12-22-glimmer-15-q8-splash/captures/04-complex-web-orchestrated/planner-after-incident.png)

### 05 雨夜电车动画 · 70/100

**70/100**。构图与光照 21/30，电车编排 19/25，天气与反射 14/20，面板、接口、流畅度和音频 10/15，运行、素材与代码 6/10。

画布为 2,880 × 1,800，未观测到外部素材请求。灯笼、天空变色和电车轮廓清楚，但建筑重复且偏平。雨有三层，电车倒影只是一小条色块。栏杆抬起时杆头朝下，行人不易辨认。代码里有合成雨声和警铃，未做主观听感评分。

七个控制接口齐全。预警、驶近、穿越、离场、空闲五个状态依次出现。前两张的暮色 / 雨量参数分别为 0.15 / 0.35 和 0.55 / 0.75，后两张为 0.95 / 1.00。收起面板后等到透明度为零再截图。确认进入穿越状态后，另用 0.05 秒小步推进，让车身进入取景区。

接口把每次 `step` 调用限制在 0.05 秒。推进三秒后仍处于预警，需要再走 52 个小步才开始驶近。两次实时加载均因椭圆半径为负抛出 `IndexSizeError`，分步取景时未重现。浏览器在 2.59 秒和 4.59 秒的两个观测窗口中，分别测得平均每秒 **52.11 和 33.76 次帧回调**，最长间隔约 100 毫秒。页面两次都自报 20 FPS。回调次数包含未完成绘制的帧。

**日落小雨** · [原始 PNG · 2880 × 1800](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/golden-hour.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/golden-hour.jpg)

![05 Glimmer 1.5 · 日落小雨](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/golden-hour.png)

**蓝调时刻，电车经过** · [原始 PNG · 2880 × 1800](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/blue-hour-tram.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/blue-hour-tram.jpg)

![05 Glimmer 1.5 · 蓝调时刻，电车经过](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/blue-hour-tram.png)

**午夜大雨** · [原始 PNG · 2880 × 1800](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/midnight.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/midnight.jpg)

![05 Glimmer 1.5 · 午夜大雨](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/midnight.png)

**午夜，收起控制面板** · [原始 PNG · 2880 × 1800](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/midnight-hud-collapsed.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/05-web-2d-animation/midnight-hud-collapsed.jpg)

![05 Glimmer 1.5 · 午夜，收起控制面板](../../assets/2026-12-22-glimmer-15-q8-splash/captures/05-web-2d-animation/midnight-hud-collapsed.png)

### 06 天文图书馆 · 76/100

**76/100**。建筑 20/25，天体仪 22/25，照明与材质 16/25，交互 12/15，性能与可靠性 6/10。首次独立类型检查和生产构建通过，Vite 提示产物达 652.85 kB。未观察到外部素材请求、未处理的页面异常或 WebGL 错误。

近景中的铜环、齿轮和行星辨识度高。第 3 机位的栏杆挡住大部分画面，第 4 机位裁掉了机械主体，第 5 机位书桌的亮部过曝。五个机位和三档灯光均可用。拖动相机后标注位置跟随变化，七个标注点中实测天体仪可打开说明卡。隐藏面板后标注仍显示，可用单独开关关闭。

| 机位 | 页面报告的三角形数 | 页面报告的绘制调用 |
| --- | --- | --- |
| 1 | 1,111,332 | 2,061 |
| 2 | 1,108,332 | 2,013 |
| 3 | 1,111,532 | 2,103 |
| 4 | 1,092,012 | 1,974 |
| 5 | 1,074,706 | 1,948 |

作品给 `meshCount` 也返回了绘制调用数。另开一次带计数器的加载，统计主视角全部渲染阶段的 WebGL 绘制调用，连续十个非空帧各有 2,063 次，其中 85 次为实例化绘制。无计数器时，主视角每秒 38.81 次帧回调，间隔 p95 为 100.1 毫秒。三倍速时两张取样画面不同，背景运动也会贡献差异。

**建筑全景** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-1.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-1.jpg)

![06 Glimmer 1.5 · 建筑全景](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-1.png)

**天体仪近景** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-2.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-2.jpg)

![06 Glimmer 1.5 · 天体仪近景](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-2.png)

**夹层阳台** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-3.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-3.jpg)

![06 Glimmer 1.5 · 夹层阳台](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-3.png)

**穹顶和星空** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-4.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-4.jpg)

![06 Glimmer 1.5 · 穹顶和星空](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-4.png)

**书桌和望远镜** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-5.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/preset-5.jpg)

![06 Glimmer 1.5 · 书桌和望远镜](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/preset-5.png)

**暖色灯光** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/warm-lighting.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/warm-lighting.jpg)

![06 Glimmer 1.5 · 暖色灯光](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/warm-lighting.png)

**太阳耀斑灯光** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/solar-lighting.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/06-web-3d-scene/solar-lighting.jpg)

![06 Glimmer 1.5 · 太阳耀斑灯光](../../assets/2026-12-22-glimmer-15-q8-splash/captures/06-web-3d-scene/solar-lighting.png)

### 07 峡谷驾驶游戏 · 82/100

**82/100**。操控与碰撞 20/25，赛道与计分 20/25，视听反馈 14/20，界面与接口 13/15，构建与测试 15/15。首次独立类型检查、10 个单元测试和生产构建通过。WebGL 2 运行期间未观察到外部素材或未处理异常。

转向能改变横向位置，跳跃到达 y = 2.97，加速槽从 100 降至 84.75。控制序列结束时行驶 215.4 米，得 30 分。此后不干预，首局在 468 米处结束，得 1,827 分。重新加载后最高分仍在。另开一局，暂停后走 30 步，得分和距离都冻结。恢复、测试伤害与重开生效。快速步进时，奖励提示覆盖在后续界面上。主画面清楚，两侧墙壁与地板横梁重复明显。

实际游玩只到第一个区域。另行调用交付的逻辑函数，区域在 600 米和 1,400 米切换，2,800 米开始循环。抽取的 4,096 组石柱都留出至少一条通道，但这不能证明多组障碍之间始终有连续可行路径。后两个区域只验证了逻辑。

**帧率会改变得分。** 程序每次更新都舍弃不足一分的部分。接触障碍前的单秒测试中，普通行驶约 28.08 米，加速行驶约 42.18 米。

| 每秒步数 | 普通得分 | 加速得分 |
| --- | --- | --- |
| 20 | 20 | 80 |
| 30 | 0 | 60 |
| 60 | 0 | 60 |
| 120 | 0 | 0 |

下方的结束画面使用了题面允许的伤害测试接口。首局自然结束的画面另外保留。

[首局自然结束](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/natural-game-over.png)

**标题** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/title.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/title.jpg)

![07 Glimmer 1.5 · 标题](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/title.png)

**驾驶中** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/gameplay.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/gameplay.jpg)

![07 Glimmer 1.5 · 驾驶中](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/gameplay.png)

**暂停** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/paused.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/paused.jpg)

![07 Glimmer 1.5 · 暂停](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/paused.png)

**游戏结束** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/game-over.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/game-over.jpg)

![07 Glimmer 1.5 · 游戏结束](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/game-over.png)

**重新开始** · [原始 PNG · 1440 × 900](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/restart.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/07-threejs-game/restart.jpg)

![07 Glimmer 1.5 · 重新开始](../../assets/2026-12-22-glimmer-15-q8-splash/captures/07-threejs-game/restart.png)

### 08 Blender 室内场景 · 68/100

用 Blender 5.1.2 重开原文件，确认有 297 个对象、289 个网格、10,884 个基础多边形、84 种材质、4 盏灯和全部 3 台指定相机。三张原图均有内容，尺寸符合要求。茶具近景能看出景深，主图却只露出一小段沙发，盆栽未入镜，吊灯被裁切。房间有 56 块木地板和 4 道横梁，地毯上没有清晰的障子光影。单椅朝正前方，杯口封死，部分树叶与树枝分离。

提交的 10 组包围盒与独立测量相差不到 0.03 毫米。问题在于接触面。家具腿底部为零，木地板顶面却在 30 毫米处。茶盘比桌面高 12.5 毫米，花瓶高 35 毫米。两个扶手与椅子其他部分至少相隔 15 毫米，吊线距顶板还差 130 毫米。证据包保留了原始自查、世界坐标包围盒和接触面复核结果。

交付的三张 Cycles 图使用 CPU，采样数依次为 128、128、64，耗时 64.55、30.06、13.85 秒。脚本检查的是 `GPU` 类型，本机设备返回 `METAL`。下方八张验收图在计时结束后用 Metal 渲染，每张 1920 × 1080，32 采样。检查对象与原报告一致，机位按本次布局选取。复查时只在内存里增设临时相机并调整渲染参数，原场景文件 SHA-256 未变。

[交付原图，广角](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/hero_wide.png) · [交付原图，茶具近景](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/tea_closeup.png) · [交付原图，俯视剖面](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/plan_cutaway.png)

**西南角广角** · [原始 PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/wide.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/01-southwest-wide.jpg)

![08 Glimmer 1.5 · 西南角广角](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/wide.png)

**从窗边回看沙发** · [原始 PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/from-window.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/02-window-reverse.jpg)

![08 Glimmer 1.5 · 从窗边回看沙发](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/from-window.png)

**东南角斜看会客区** · [原始 PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/southeast.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/03-southeast-diagonal.jpg)

![08 Glimmer 1.5 · 东南角斜看会客区](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/southeast.png)

**正看整面书墙** · [原始 PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/book-wall.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/04-shelving-front.jpg)

![08 Glimmer 1.5 · 正看整面书墙](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/book-wall.png)

**沙发视角看向窗户** · [原始 PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/from-sofa.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/05-sofa-to-window.jpg)

![08 Glimmer 1.5 · 沙发视角看向窗户](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/from-sofa.png)

**茶盘与茶具近景** · [原始 PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/tea.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/06-tea-closeup.jpg)

![08 Glimmer 1.5 · 茶盘与茶具近景](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/tea.png)

**室内高位俯看家具与地面** · [原始 PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/overhead.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/07-raised-floor-view.jpg)

![08 Glimmer 1.5 · 室内高位俯看家具与地面](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/overhead.png)

**低机位仰看吊灯与天花** · [原始 PNG · 1920 × 1080](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/ceiling.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/blender-multi-angle/pairs/08-pendant-upward.jpg)

![08 Glimmer 1.5 · 低机位仰看吊灯与天花](../../assets/2026-12-22-glimmer-15-q8-splash/captures/08-blender-interior/ceiling.png)

### 09 Unity 弹珠游戏 · 82/100

**第 09 题的首次运行遇到主机故障。** 该次用时 3,600 秒，记录 18 条完成请求、3,240 条采样。Unity 许可客户端停在 macOS 的 `sync()`，系统自带同步命令也未及时返回。两次编辑器引导在编译前因无法连接许可客户端退出，返回码 199。期间验收者试开 Unity Hub，并尝试另一套已安装的官方许可客户端。编辑器拒绝了旧协议。验收者还在搜索进入网络卷后停止了模型发起的全盘查找。没有修改模型代码。

首次交付按落盘内容得 28/100，与前八题合计为 **647/900**。按原九次运行合计，净用时 7,203 秒，346 条请求，6,472 条主机采样，加权预填 545.45 tok/s、加权生成 58.78 tok/s、平均 TTFT 1,734.93 ms。首轮第 09 题的引导、构建、测试、玩法与代码质量依次为 6、0、5、12、5 分。保存了 11 份 C# 源码，未生成主场景、测试 XML 和应用。另用 Unity 附带的 Roslyn 离线检查源码，发现三处无法解析的 `AudioSampleType`，另有一处把 GameObject 传给需要 Transform 的方法。编辑器阻塞，模型没有机会利用这些编译反馈。这些诊断没有计作 Unity 实测。

正式复测前，在独立目录用相同版本的编辑器创建空项目。空项目检查有 1 次未通过，随后用时 120.68 秒的检查返回 0，版本和项目目录校验通过。另按题目要求从命令行创建两个空白 URP 工程，两次均得到 59 个程序集。网络复制期间耗时 174.22 秒，对应的复制进程退出后用时 29.47 秒。作为参照，原 Qwen4 和 Flash Next 创建项目的工具调用分别耗时 37.84 秒和 34.84 秒，计时起止点略有不同。以上检查均未计入得分或用时。

随后使用同一题面、客户端、时限和监控在空目录重新运行第 09 题。模型未收到先前结果或修复建议。正文和双评审使用这次可正常调用编辑器的运行。首轮遥测、验收和评分在证据包的 `interrupted-09/` 内单列，未并入主表。

**计分运行用时 616 秒，得 82/100。** 项目与引导 20/20，arm64 构建 20/20，测试 20/20，玩法 12/25，代码组织与视觉 10/15。创建项目的工具调用用时 33.879 秒。工程采用 Unity 6000.6.12f1、URP 17.6.0 和 Input System 1.20.1，与两份历史交付一致。模型自行修复了输入系统引用缺失等编译问题。最终场景已注册，工程保存三份关卡数据，几何体和 HUD 在运行时生成。最终引导和构建日志有 CS0618 弃用警告，C# 错误为 0。arm64 应用能启动。另做 `codesign --verify` 时，工具提示应用包根目录有未纳入签名的内容，该处存在 `unity-build.provenance.json`。签名不属于原题计分项。

**测试全过，玩家却无法开始。** 最终 XML 为 EditMode 5/5、PlayMode 5/5。早期观察到的 PlayMode 为 3/5。模型调整了等待时序和刚体位置设置，修复了开关和坠落重生用例。测试直接调用 `StartGame()`，输入测试仅检查注入移动后弹珠仍然存在。实测 macOS 成品，Start 按钮可见，点击中心仍停在标题页。回车未启动，按 E 可转动菜单后的镜头，Esc 仍留在标题页。下方四图按对应检查点展示实际状态，无法正常进入第一关和暂停页。

**在独立副本中复查**，Start 尺寸为 220 × 50，场景有一个射线检测器，活动的 EventSystem 和输入模块均为 0，没有组件向按钮派发指针事件。参照同系列历史测试对无法进入游戏的处理，标题页阻断扣 10 分。默认相机正背向第一关终点。操作提示与按钮重叠，场景以方块为主，背景为纯灰色，也影响了体验。

首次无界面虚拟键盘检查未测到移动。第二个副本直接调用开始按钮回调后进入游戏，使用作品自带接口注入前进输入，弹珠朝远离终点的方向移动 0.32 米，注入跳跃后升高 1.42 米。调用暂停回调后计时停止。直接调用开关、碎片和传送门方法，三关分别打开 1 / 2 / 1 道门、收集 4 / 4 / 5 个碎片，最终到达胜利状态。第三个副本重复验证了三次关卡切换。以上只能证明内部方法的行为，未通过正常操作通关。每次复查都确认原工程 Assets、Packages、ProjectSettings 下的 116 个文件内容未变。以下附加链接为副本相机画面，不含界面层，第二组把镜头转过 180° 以查看路线。

[第 1 关，默认镜头](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-diagnostic-stage-1.png) · [第 2 关，默认镜头](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-diagnostic-stage-2.png) · [第 3 关，默认镜头](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-diagnostic-stage-3.png) · [第 1 关，旋转镜头](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-direct-stage-1.png) · [第 2 关，旋转镜头](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-direct-stage-2.png) · [第 3 关，旋转镜头](../../assets/2026-12-22-glimmer-15-q8-splash/supplements/unity-direct-stage-3.png)

**成品标题页** · [原始 PNG · 1440 × 964](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-title.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/title.jpg)

![09 Glimmer 1.5 · 成品标题页](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-title.png)

**点击 Start 后仍在标题页** · [原始 PNG · 1440 × 964](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-click.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/gameplay.jpg)

![09 Glimmer 1.5 · 点击 Start 后仍在标题页](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-click.png)

**按 E 转动标题页后的镜头** · [原始 PNG · 1440 × 964](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-rotate.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/orbit.jpg)

![09 Glimmer 1.5 · 按 E 转动标题页后的镜头](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-rotate.png)

**按 Esc 后仍未进入暂停页** · [原始 PNG · 1440 × 964](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-escape.png) · [对照旧图](https://leoli-dev.github.io/llm-test-reports/assets/2026-12-06-qwen4-flash-next-splash/pairs/09-unity-game/paused.jpg)

![09 Glimmer 1.5 · 按 Esc 后仍未进入暂停页](../../assets/2026-12-22-glimmer-15-q8-splash/captures/09-unity-game/focused-escape.png)

## 3. Codex 与 Antigravity 代码评审

两位评审分别给 13 个项目的代码质量、逻辑正确性和架构打分。Codex 也负责本次验收，在读取另一方结果之前保存自己的分数。Antigravity 使用 Gemini 4 Neon High，只收到题面、带行号的交付源码和脱敏验收事实，未收到基准分和 Codex 分数。本轮未调用 Claude。Qwen 两组使用[原评审记录（私有）](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/tree/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/reports/review)中同名两方的数据重新加权，没有重新评审，历史模型版本可能有差异。[Codex](../../assets/2026-12-22-glimmer-15-q8-splash/review/codex.json) · [Antigravity](../../assets/2026-12-22-glimmer-15-q8-splash/review/neon.json) · [计分明细](../../assets/2026-12-22-glimmer-15-q8-splash/review/paired-scores.json) · [逐项评审分数（CSV）](../../assets/2026-12-22-glimmer-15-q8-splash/review/project-scores.csv)。

每维满分 100。95–100 为出色，85–94 为扎实，70–84 有明显缺口，50–69 有重大问题，低于 50 为未完成或严重缺失。代码质量看可读性、错误处理与测试组织，逻辑看规格、算法和边界，架构看职责、依赖与性能。评审、维度和题内项目各自等权，最后等权合并八道代码题。数学没有代码，不参与此项。全部使用未舍入值计算。这些分数独立于 900 分基准。

| 模型 | Codex | Antigravity | 代码 | 逻辑 | 架构 | 综合 |
| --- | --- | --- | --- | --- | --- | --- |
| Glimmer 1.5 | 75.29 | 65.88 | 73.04 | 67.02 | 71.69 | 70.58 |
| Qwen4 | 89.44 | 81.98 | 87.11 | 82.34 | 87.67 | 85.71 |
| Flash Next | 90.26 | 85.17 | 88.26 | 85.62 | 89.26 | 87.71 |

### 八题均值

| 任务 | Glimmer 代码 | 逻辑 | 架构 | Glimmer 均值 | Qwen4 均值 | Flash Next 均值 |
| --- | --- | --- | --- | --- | --- | --- |
| 02 四语言算法 | 86.12 | 93.50 | 90.50 | 90.04 | 89.67 | 93.88 |
| 03 三个工具 SPA | 70.17 | 64.67 | 73 | 69.28 | 80.67 | 87.50 |
| 04 地铁出行网站 | 76.50 | 65 | 74.50 | 72.00 | 85.67 | 88.83 |
| 05 雨夜电车动画 | 66 | 61 | 63.50 | 63.50 | 85.83 | 76.17 |
| 06 天文图书馆 | 71.50 | 74.50 | 67 | 71.00 | 92.83 | 88.00 |
| 07 峡谷驾驶游戏 | 76.50 | 66 | 73 | 71.83 | 79.33 | 91.00 |
| 08 Blender 室内场景 | 65.50 | 58.50 | 62.50 | 62.17 | 91.67 | 84.67 |
| 09 Unity 弹珠游戏 | 72 | 53 | 69.50 | 64.83 | 80.00 | 91.67 |
| **八题等权** | 73.04 | 67.02 | 71.69 | 70.58 | 85.71 | 87.71 |

### 十三个项目

| 项目 | Codex 代码 / 逻辑 / 架构 | 均值 | Antigravity 代码 / 逻辑 / 架构 | 均值 | 两方代码 / 逻辑 / 架构 | 综合 |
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

## 4. 原基准评分

每题 100 分。点击 Glimmer 分数可看评分明细。† 表示达到墙钟限时，按落盘交付物评分。沿用原[评分规则](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/eval/RUBRIC.md)和[执行流程](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/blob/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722/WORKFLOW.md)（私有）。证据包的 `protocol/` 内另附评分规则、实发题面和两处浏览器指令差异。

| 题目 | 工具 | 限时（分） | Glimmer | Qwen4 | Flash Next | 比 Qwen4 | 比 Flash |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 01 数学 | Pi 无工具 | 15 | [62](../../assets/2026-12-22-glimmer-15-q8-splash/grades/01-math.json) | 0 | 0 | +62 | +62 |
| 02 四语言算法 | DSH | 35 | [100](../../assets/2026-12-22-glimmer-15-q8-splash/grades/02-coding.json) | 97 | 100 † | +3 | 0 |
| 03 三个工具 SPA | Pi | 40 | [77](../../assets/2026-12-22-glimmer-15-q8-splash/grades/03-spa-tools.json) | 91 | 94 | −14 | −17 |
| 04 地铁出行网站 | DSH | 60 | [84](../../assets/2026-12-22-glimmer-15-q8-splash/grades/04-complex-web-orchestrated.json) | 94 | 86 † | −10 | −2 |
| 05 雨夜电车动画 | Pi | 30 | [70](../../assets/2026-12-22-glimmer-15-q8-splash/grades/05-web-2d-animation.json) | 94 | 89 | −24 | −19 |
| 06 天文图书馆 | DSH | 45 | [76](../../assets/2026-12-22-glimmer-15-q8-splash/grades/06-web-3d-scene.json) | 93 | 87 † | −17 | −11 |
| 07 峡谷驾驶游戏 | Pi | 45 | [82](../../assets/2026-12-22-glimmer-15-q8-splash/grades/07-threejs-game.json) | 93 | 96 | −11 | −14 |
| 08 Blender 室内场景 | DSH | 45 | [68](../../assets/2026-12-22-glimmer-15-q8-splash/grades/08-blender-interior.json) | 92 | 84 | −24 | −16 |
| 09 Unity 弹珠游戏 | Pi | 60 | [82](../../assets/2026-12-22-glimmer-15-q8-splash/grades/09-unity-game.json) | 96 | 98 | −14 | −16 |
| **总分 / 900** | — | — | 701 | 750 | 734 | −49 | −33 |
| **去掉数学 / 800** | — | — | 639 | 750 | 734 | −111 | −95 |

### 首次独立验收

本表记录交卷后对原件的首次验收。限时内模型可以自行测试和改错。组件测试通过仍可能遗漏交互问题。Unity 以交卷时留下的构建日志、二进制文件和 XML 为准，主机故障单列于第 09 题。

| 任务 | 构建或加载 | 测试与抽查 |
| --- | --- | --- |
| 01 数学 | 无需构建 | 交卷一次，批改四道小题 |
| 02 四语言算法 | 四份程序编译或运行成功 | 13/13 对拍与规模测试均通过 |
| 03 三个工具 SPA | 静态模块加载成功 | 单元测试 23/23。无效 Cron 输入触发异常。 |
| 04 地铁出行网站 | 类型检查、构建通过 | 单元测试 24/24。独立票价检查发现 10 处不一致。 |
| 05 雨夜电车动画 | 静态页面加载成功 | 首次实时加载出现 Canvas IndexSizeError。 |
| 06 天文图书馆 | 类型检查、构建通过 | 试过五个机位和三种灯光，绘制次数显示有误。 |
| 07 峡谷驾驶游戏 | 类型检查、构建通过 | 单元测试 10/10。分数随帧率变化。 |
| 08 Blender 室内场景 | 保存的场景可重新打开 | 三张原图齐备。接触检查发现悬空和穿插。 |
| 09 Unity 弹珠游戏 | arm64 构建通过验收 | EditMode 5/5 · PlayMode 5/5 |

三组算法题都通过原验证器的 13 个用例。第 04 题的 Glimmer、Qwen4、Flash Next 分别使用 4、11、6 个同模型子会话。第 09 题的历史 EditMode / PlayMode 结果分别为 Qwen4 的 8/8、5/5 和 Flash Next 的 12/12、9/9。不同作品的测试用例由各自模型编写，覆盖范围有差别。

## 5. 性能遥测

九项任务共运行 **4,219 秒**，累计 **3,780 条主机样本**和 **363 条完成请求**。每题启动前检查服务模型、上下文和运行配置。结束后逐条核对 Splash 完成事件、请求编号和采样数。请求号只在同一服务进程内唯一，进程区分见压缩包的 `service-sessions.json`。开始但未记录完成的请求有 0 条，缺少 TTFT 明细的已完成请求有 0 条。[下载性能数据及校验清单](../../assets/2026-12-22-glimmer-15-q8-splash/performance.zip)。

![Glimmer 九题 CPU、GPU、内存和 Metal 变化](../../assets/2026-12-22-glimmer-15-q8-splash/traces_CN.svg)

### 跨任务汇总

| 模型 | 秒 | 请求 | 输出 token | 加权预填 | 冷预填 | 加权生成 | 平均 TTFT（ms） | 采样 | 输入缓存比例（%） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Glimmer 1.5 | 4,219 | 363 | 257,463 | 536.46 | 950.17 | 58.50 | 1,700.30 | 3,780 | 97.30 |
| Qwen4 | 9,908 | 860 | 1,490,992 | 2,403.37 | 2,820.41 | 124.18 | 1,098.79 | 9,079 | 98.80 |
| Flash Next | 15,889 | 872 | 1,233,880 | 986.99 | 1,734.05 | 68.51 | 1,424.07 | 14,176 | 98.85 |

速率单位均为 tok/s。预填按未缓存 token 总量除以 Splash 的自身预填时长之和，冷请求的缓存 token 为零。生成按总输出 token 除以各请求生成时长之和，并发运行的子代理也各自计时。首 token 延迟（TTFT）来自服务端。总用时只相加正式任务的墙钟时间，包含模型自身的工具调用、编译和渲染，不包含题间的独立验收。并发数量、缓存命中、输出长度及分词方式都会影响比较。

### 按题对照

| 题号 | 秒，Glimmer / Qwen4 / Flash | 加权生成，顺序同左 | Glimmer 最大输入 | 冷 / 全部 TTFT 均值（ms） | 最多同时在途请求 |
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

[27 条逐题对照记录（CSV）](../../assets/2026-12-22-glimmer-15-q8-splash/comparison.csv) 收录三组运行各自的上下文、用时、得分和各项性能统计。点击下方请求表中的题号可查看 Glimmer 逐题遥测摘要。

### Glimmer 推理吞吐、延迟与用时

| 题号 | 预填加权 / 冷 | 预填 p50 / 最大 | 生成加权 | 生成 p50 / p95 / 最大 | tok/cycle | 首条 TTFT | 冷均 TTFT | TTFT 均值 / p50 / p95 / 最大 | 秒 |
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

TTFT 各列单位为毫秒。首条指该题第一条请求。冷请求均值只统计无缓存输入，若没有符合条件的请求则记为“—”。tok/cycle 为每次推测解码周期的平均输出 token 数。

### 主机和 Splash 资源

| 题号 | CPU 均 / p95 / 峰 % | Splash CPU 均 / 峰 % | GPU 均 / p95 / 峰 % | Renderer 均 % | Tiler 均 % | 内存均 / 峰 GiB | 内存均 / 峰 % | 非空闲峰 GiB | Swap 峰 MB | RSS 峰 GiB | Metal 均 / 峰 GiB |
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

CPU 为整机利用率，Splash CPU 为进程原始百分比，可超过 100%。内存使用 Active + Wired + Compressed，非空闲峰值单列。Swap 的起点 / 峰值 / 终点为 **8,815.38 / 8,815.38 / 8,735.38 MB**，初始占用已存在。Metal 峰值为进程高水位，可能来自上一题。主机数据包括同机应用和后台负载。本轮期间有来自网络存储的大批量文件复制。具体重叠区间与影响未单独测量，无法据此确定系统同步等待的成因。

### 请求、token 和采样

| 题号 | 工具 | 总请求 / 冷请求 | 输入 / 已缓存 / 输出 token | 采样数 | 间隔中位 / 最大（秒） | 退出码 | 超时 |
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

采样目标间隔为 1 秒，实际各题间隔中位数为 1.11–1.12 秒，最大间隔为 2.77 秒。计数含题内子代理和监控窗口内所有完成请求。原始时间序列保留采样时间和各项读数。已移除凭据、进程编号、私人目录及完整客户端会话。

第 05 题的 268 条样本中，1 条缺少 Metal 与在途请求读数，首次出现在 2026-12-23T03:55:07Z。第 08 题的 454 条样本中，5 条缺少 Metal 与在途请求读数，首次出现在 2026-12-23T04:23:08Z。原始记录保留空值。各字段使用有效样本计算，未补零或插值。

### 后台请求敏感性检查

| 模型 | 剔除数 | 预填原值 / 调整 | 生成原值 / 调整 | TTFT 原值 / 调整 |
| --- | --- | --- | --- | --- |
| Glimmer 1.5 | 0 | 536.46 / 536.46 | 58.50 / 58.50 | 1,700.30 / 1,700.30 |
| Qwen4 | 13 | 2,403.37 / 2,404.56 | 124.18 / 124.18 | 1,098.79 / 1,112.17 |
| Flash Next | 0 | 986.99 / 986.99 | 68.51 / 68.51 | 1,424.07 / 1,424.07 |

Glimmer 的服务日志记录 `enable_thinking`，没有旧格式的 `thinking on/off` 后缀。原监控器的 `thinking_on` 有 363 条空值。另按请求号核对了 363 条完成记录，其中 363 条显式启用思考，详见 `request-options.json`。

沿用原报告的条件，单独排除关闭 thinking 且输入 / 输出为 954 / 2 或 1,278 / 12 token 的请求。该模式只能识别疑似请求。主表保留所有完成记录，复算也无法消除当时的资源竞争。

## 6. 综合总结

**Glimmer 交出了数学答卷，四语言算法拿到满分。** 数学得 62 分，两份历史 Qwen 答卷为空。算法题中，Qwen4 得 97 分，Flash Next 同为满分。合计九题，Glimmer 比 Qwen4 少 49 分，比 Flash Next 少 33 分。只看八道代码题，差距扩大到 111 分和 95 分。与 Qwen4 分差最大的三项是 08 Blender 室内场景 (−24)、05 雨夜电车动画 (−24)、06 天文图书馆 (−17)。网页测试中的运行异常、按帧率变化的分数和茶室中的悬空物件，都能在具体操作或几何数据中复核。

**Glimmer 输出更少，完成九题的总用时也更短。** 本轮 Glimmer 的任务总用时比历史 Qwen4 少 57.4%，同时少生成了 82.7% 的 token。加权生成速度只有 Qwen4 的 47.1%。模型调用次数、输出长度、工具等待和并发都会改变完工时间。Splash Metal 峰值低了 40.46 GiB，但两组实际最长输入分别为 63,214 和 291,609 token。不能据此估算填满 512K 后会节省多少内存。

**代码评审给出了另一组证据。** 同一双评审口径下，Glimmer 得 70.58，Qwen4 得 85.71，Flash Next 得 87.71。Glimmer 的最高项为 02 四语言算法（90.04），最低项为 08 Blender 室内场景（62.17）。Codex 和 Antigravity 分别给出 75.29 和 65.88，可结合代码行号核对评分分歧。

### 实际操作能否继续

[原报告的用户试玩](https://leoli-dev.github.io/llm-test-reports/index_CN.html#test=CAP-QWEN4-FLASH-NEXT)记录了两次与高分不相符的体验。Qwen4 的 Unity 得 96 分，第二关却仍被上一关的结算界面挡住。Flash Next 能换关，峡谷驾驶游戏则出现阻断正常行驶的场景问题。Glimmer 的驾驶游戏可以运行，但得分随帧率变化。它的 Unity 虽有 10 项测试通过，玩家却连标题页都无法离开。三组均保留各自评分。历史用户反馈和本轮验收由不同的人或工具完成，不能据此给出统一的人工排名。

在这台 M5 Max 上，若优先考虑复杂网页和视觉交付，我会保留 Qwen4 作为首选。Glimmer Q8 适合用来交叉检查算法，或在希望降低模型驻留开销时试用。三组记录各自只代表一轮任务，软件版本、浏览器和背景负载不同。截图来自验收操作，未收集额外的用户试玩反馈。
