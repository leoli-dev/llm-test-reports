# Qwen4-35B-A3B 实测对比 · Strata Ultra Q8 与 Splash Q8_0

在同一台 128 GiB M5 Max 上，两个引擎都跑完了 512K，五个检索键全部答对。差距最大的是等待首个内容的时间。512K 时，Strata 等了 **16 分 40 秒**，Splash 等了 **3 分 10 秒**，相差约 **13 分 30 秒**。

每档各测一次，两边输入哈希一致、缓存命中为零，均生成 512 tokens。Strata 使用 Ultra 与 MTP，Splash 使用 GGUF Q8_0 与 DFlash2。首内容由同一客户端计时，吞吐则采用各引擎的计时口径。

## 等多久能看到首个内容？（秒，越低越好）

| 窗口 | Strata | Splash | Splash 节省时间 |
|---|---:|---:|---:|
| 128K | 217.69 | 32.54 | 185.15 s |
| 256K | 465.23 | 74.07 | 391.16 s |
| 512K | 1,000.23 | 190.14 | 810.09 s |

## 读入长提示的速度（tok/s，越高越好）

| 窗口 | Strata | Splash | Splash / Strata |
|---|---:|---:|---:|
| 128K | 599.9 | 4,012.7 | 6.69× |
| 256K | 562.5 | 3,532.9 | 6.28× |
| 512K | 523.7 | 2,754.9 | 5.26× |

## 持续生成的速度（tok/s，越高越好）

| 窗口 | Strata | Splash | Splash / Strata |
|---|---:|---:|---:|
| 128K | 114.6 | 222.3 | 1.94× |
| 256K | 100.2 | 229.5 | 2.29× |
| 512K | 92.1 | 182.6 | 1.98× |

## 检索、边界与基础能力

三档实际输入分别为 130,552、261,624 和 523,768 tokens。两边每档均检索到 5/5 个键，随后短请求均成功。两边在 512K 配置下都拒绝了 524,368-token 输入。Splash 的规划器标出 1M 上限，实测最高为 512K。

| 基础测试 | Strata | Splash |
|---|---|---|
| 短算术 | 通过 | 通过，`391` |
| 商品编号 OCR | 通过 | 通过，`JX-7419` |
| 双图柱状图对比 | 通过 | 格式失败。在解释中答对蓝色，并用满 64 token 上限。 |
| 工具名称与 SKU | 通过 | 通过，`lookup_stock` 和 `TEST-279` |


每档各跑一次。两边采用各自支持的权重、表量化、视觉投影和推测解码方式。Splash 使用请求生命周期时间计算吞吐，首内容时间均由同一 SSE 客户端测量。[逐请求对照数据](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-qwen4-comparison.json)

## Pi 玻璃球成品对照

| 浏览器验收项 | Strata 版 | Splash 版 |
|---|---:|---:|
| 园区 | 9 | 9 |
| 景点和布景条目 | 90 | 51 |
| 人物条目 | 26 | 16 |
| 天气模式 | 5 | 5 |
| 连续缩放、拍照、PNG 导出、390 px 布局 | 通过 | 通过 |

Strata 版的图鉴经过一轮专门的覆盖扩充。Splash 版有 16 个人物微缩模型，1 个景点标注为仅索引，多个条目共用同一园区定位。统计口径为图鉴条目和代表性几何。Splash 导出的 PNG 为 1440 × 900，手机图鉴可以展开和收起，所测视图无 JavaScript 错误。[总览](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-pi-overview.png) · [拍照模式](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-pi-photo-mode.png) · [手机布局](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-pi-mobile.png) · [浏览器证据](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-pi-browser.json)

## 玻璃球配对截图 · 2026-12-04

[打开 Strata 玻璃球](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/strata.html) · [打开 Splash 玻璃球](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/splash.html)

两版 HTML 为 Pi 测试交付的单文件成品，内联同一份 Three.js。截图使用 Thorium 156，每组匹配天气和页面时钟。桌面为 1440 × 900，手机为 390 × 844，像素比均为 1。背面从各自全景水平拖拽约 180°，近景与拍照用两版各自的控件。模型生成的相机与构图保留原样。点击任一截图可查看原图。 [截图条件与浏览器记录](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/screenshot-protocol.json)

### 配对观察

- **玻璃球与园区。** Strata 的玻璃反光更强，黄铜色底座更醒目，全景中园区占比更小。Splash 的球体更大、建筑对比更高，天气与光阴控件集中在右侧。
- **天气与光照。** 两版从飘雪切到大雪时，雪粒都更密。Strata 的大雪还会遮住大部分园区，Splash 仍能看清建筑。雾天两版都明显遮挡园区。傍晚与夜景中，Strata 偏暖，Splash 偏冷蓝。
- **近景与手机。** 两版都能定位到城堡并进入取景界面。夜间拍照时，Strata 的构图更近，城堡窗户偏暖；Splash 保留了更多周围游乐设施。手机端 Strata 保留可见的天气与时间控件，Splash 把它们收进可折叠面板。

这些是两份生成页面的表现，推理配置、生成细节和修复过程存在差异。

#### 正面 · 晴朗，12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/01-clear-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/01-clear-strata.png" alt="Strata · 正面 · 晴朗，12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/01-clear-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/01-clear-splash.png" alt="Splash · 正面 · 晴朗，12:00" width="400"></a> |

#### 正面 · 飘雪，12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/02-snow-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/02-snow-strata.png" alt="Strata · 正面 · 飘雪，12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/02-snow-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/02-snow-splash.png" alt="Splash · 正面 · 飘雪，12:00" width="400"></a> |

#### 正面 · 大雪，12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/03-blizzard-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/03-blizzard-strata.png" alt="Strata · 正面 · 大雪，12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/03-blizzard-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/03-blizzard-splash.png" alt="Splash · 正面 · 大雪，12:00" width="400"></a> |

#### 正面 · 雨，12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/04-rain-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/04-rain-strata.png" alt="Strata · 正面 · 雨，12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/04-rain-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/04-rain-splash.png" alt="Splash · 正面 · 雨，12:00" width="400"></a> |

#### 正面 · 雾，12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/05-fog-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/05-fog-strata.png" alt="Strata · 正面 · 雾，12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/05-fog-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/05-fog-splash.png" alt="Splash · 正面 · 雾，12:00" width="400"></a> |

#### 正面 · 傍晚晴朗，17:30

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/06-dusk-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/06-dusk-strata.png" alt="Strata · 正面 · 傍晚晴朗，17:30" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/06-dusk-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/06-dusk-splash.png" alt="Splash · 正面 · 傍晚晴朗，17:30" width="400"></a> |

#### 背面 · 飘雪，12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/07-rear-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/07-rear-strata.png" alt="Strata · 背面 · 飘雪，12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/07-rear-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/07-rear-splash.png" alt="Splash · 背面 · 飘雪，12:00" width="400"></a> |

#### 梦幻世界近景 · 晴朗，12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/08-fantasyland-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/08-fantasyland-strata.png" alt="Strata · 梦幻世界近景 · 晴朗，12:00" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/08-fantasyland-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/08-fantasyland-splash.png" alt="Splash · 梦幻世界近景 · 晴朗，12:00" width="400"></a> |

#### 微缩拍照模式 · 夜间飘雪，21:30

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/09-night-photo-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/09-night-photo-strata.png" alt="Strata · 微缩拍照模式 · 夜间飘雪，21:30" width="400"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/09-night-photo-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/09-night-photo-splash.png" alt="Splash · 微缩拍照模式 · 夜间飘雪，21:30" width="400"></a> |

#### 手机全景 · 飘雪，12:00

| Strata | Splash |
|---|---|
| <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/10-mobile-strata.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/10-mobile-strata.png" alt="Strata · 手机全景 · 飘雪，12:00" width="195"></a> | <a href="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/10-mobile-splash.png"><img src="../../assets/2026-12-04-qwen4-ultra-q8-strata-context/snowglobe/10-mobile-splash.png" alt="Splash · 手机全景 · 飘雪，12:00" width="195"></a> |

## 测试方法与运行记录

2026-12-04 在本机 Apple M5 Max（18 核 CPU、40 核 GPU、128 GiB 统一内存）运行，**实验时系统**为 macOS 27.2.1 (26B131)。Strata Terminal 0.2.27、Control 0.1.74.2、Qwen4 Metal 0.1.74。Ultra 权重 28.08 GB，另配 21.76 GB 的 Q8_0 n-gram 表、视觉和 MTP。Metal 使用 INT8 KV，单请求，关闭 Loop 与思考。[Strata 0.2.27](https://github.com/Niko1221/Strata/releases/tag/v0.2.27) · [Ultra Q8](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/tree/e41f3637798568c4e0f7844bf14c217bbbe0f69e)

## 基础测试

| 用例 | 结果 | 响应 |
|---|---|---|
| 短算术 | ✓ | 391 |
| 商品编号 OCR | ✓ | JX-7419 |
| 双图柱状图对比 | ✓ | Blue |
| 工具调用参数 | ✓ | [{'index': 0, 'id': 'call_c43a993e41da4683afa7cb63', 'type': 'function', 'function': {'name': 'lookup_stock', 'arguments': ''}}, {'index': 0, 'function': {'arguments': '{'}}, {'index': 0, 'function': {'arguments': '"sku":"'}}, {'index': 0, 'function': {'arguments': 'TEST'}}, {'index': 0, 'function': {'arguments': '-'}}, {'index': 0, 'function': {'a |

[ocr-card.png](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/ocr-card.png) · [chart-1.png](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/chart-1.png) · [chart-2.png](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/chart-2.png)

## 近满窗性能

| 窗口 | 实际输入 | 输出 | 检索 | 预填充 tok/s | 解码 tok/s | 首内容秒数 | 引擎 RSS 峰值 GiB | 缓存 token | 短请求恢复 |
|---|---|---|---|---|---|---|---|---|---|
| 128K | 130,552 | 512 | 5/5 | 599.9 | 114.6 | 217.69 | 14.9 | 0 | ✓ |
| 256K | 261,624 | 512 | 5/5 | 562.5 | 100.2 | 465.23 | 14.1 | 0 | ✓ |
| 512K | 523,768 | 512 | 5/5 | 523.7 | 92.1 | 1,000.23 | 10.6 | 0 | ✓ |

边界验证输入 524,368 tokens，服务返回 HTTP 400。

沿用之前 Strata 256K 压测的五键方法。合成档案中的键位于约 1%、25%、50%、75%、99%。三档分别重启，使用不同档案，服务端先计数并预留 512 个输出 token 与 8-token 边距。要求先返回键值 JSON，随后续写 SQL 用于测解码速度。只评分检索。三轮均返回了带代码围栏的 JSON，五个键值全部正确。采样期间系统 swap 用量保持 170.06 MiB。首内容时间由客户端 SSE 测量，吞吐取引擎值，RSS 取采样峰值。

本轮每档一次，覆盖到 Ultra 在此发行版的 512K 上限。视觉为独立短请求。RSS 仅为引擎进程采样，统一内存总占用未测。证据包含报错、MTP 接受数和 swap 采样。测试脚本 SHA-256 为 dc8ebfd498ffffb19e18dc481b81208d7572000062d88935cbeea646c8f40659。 [逐请求证据](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/results.json) · [复现脚本](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/bench.py)

128K 由 Strata 启动器启动。启动器在准备 256K 配置时漏传 Q8 参数，曾尝试下载 Q4 n-gram 表。中止了这次准备，再直接用 128K 已验证的 Q8 配置启动 256K 与 512K，仅改最大窗口和日志路径。近满窗请求均为同一套权重与配置。

## Pi 编码与浏览器基线 · 2026-12-04

Pi 1.7.0 使用 262,144 token 窗口、32,768 token 输出上限和 `medium` thinking。中文任务要求用 Three.js 写成 Anaheim 迪士尼乐园冬景微缩单页。成品索引 9 个园区、90 个景点和 26 个人物。Thorium 验证了五种天气、夜景、步进 0.1 的缩放、拍照模式、PNG 下载和 390 px 窄屏布局。页面用程序化资产，内联 Three.js r160.1。初次工具调用触及输出上限，浏览器也发现运行错误，随后完成修复。打包时对 Pi 生成的编辑做了空白修正再应用。[总览](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/strata-pi-overview.png) · [拍照模式](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/strata-pi-photo-mode.png)

## Splash 格式验证

Pi 测试完成后已关停 Strata 测试服务。独立安装的 Splash 1.7.6 分别拒绝了 Ultra 文件和 Q8_0 PLE GGUF。后者返回 `unsupported GGUF model architecture: strata-ple`。Strata 使用混合精度 Ultra 权重包和独立的 Q8_0 n-gram 表。Splash 的 Qwen4 路径使用完整的 Q8_0 GGUF、视觉投影和 RadixArk DFlash2 草稿模型。两套配置的权重表示和推测解码方式有差异。本轮选定两边都使用 Qwen4。[Ultra 格式验证](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-strata-compatibility.json) · [PLE GGUF 格式验证](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/strata-ple-compatibility.json) · [Splash 1.7.6](https://github.com/incoai/splash/releases/tag/1.7.6)

## Splash 1.7.6 的 Qwen4 Q8_0 实测

主权重来自 ggml-org 的 Q8_0 GGUF，固定到修订 `06c1bf24df22f0045948928730f4ac8169a81f30`。Splash 拒绝了随附的 Q8_0 视觉投影。该模型的投影张量需为 F16、BF16 或 F32。本轮使用同模型的 Unsloth F16 投影和 RadixArk DFlash2 草稿。主权重 GGUF 的张量头显示其分层 token 嵌入表采用 IQ4_NL，Strata 对应表采用 Q8_0。两边均使用 INT8 KV 与单请求槽。[Splash 主权重](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/06c1bf24df22f0045948928730f4ac8169a81f30) · [F16 投影](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/85a51187d937d87d799be9a10fa30732ee31432c/mmproj-F16.gguf) · [文件校验与基础测试输出](../../assets/2026-12-04-qwen4-ultra-q8-strata-context/splash-qwen4-setup-and-smoke.json)

### Splash 的 Pi 运行记录

在 Splash 上复用同一份初始提示词，Pi 1.7.0 使用 262,144 token 窗口及 `medium` thinking。引擎记录确认收到 `effort medium` 并开启思考，算术请求答出 391，使用了 11 个 reasoning tokens。首次大段写入触及 32,768 token 输出上限，Pi 随后分段写入并生成了可运行的页面。

Pi 在调试截图时自行调用了 Google Chrome，违反了本轮的 Thorium 要求。在运行 11 分 24 秒时停止了该轮。后续两轮只开放文件工具，修复时钟显示少一分钟和手机端图鉴打开后无法折回的问题。最终页面内联同一份 Three.js r160.1，浏览器验收证据均取自 Thorium 156.0.8078.28。
