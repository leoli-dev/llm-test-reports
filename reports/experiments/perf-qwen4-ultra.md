# Qwen4 on Strata and Splash from 128K to 512K

[English](perf-qwen4-ultra.md) | [简体中文](perf-qwen4-ultra_CN.md)

| Item | Record |
|---|---|
| Date | 2026-12-04 |
| Model | Qwen4-35B-A3B Ultra + PLE Q8_0 / GGUF Q8_0 |
| Engine | Strata Metal, Splash 1.7.6 |
| Inference location | local |
| Inference hardware | Apple M5 Max, 40-core GPU, 128 GiB unified memory |
| Test-time OS | macOS 27.2.1 (26B131) |

Matched Strata and Splash runs of Qwen4-35B-A3B at 128K, 256K and 512K, plus vision, tools and the Pi HTML task.

[Full report](../originals/2026-12-04-qwen4-ultra-q8-strata-context.md)
