# Qwen4 · Strata 与 Splash 128K–512K 本机对照

[English](perf-qwen4-ultra.md) | [简体中文](perf-qwen4-ultra_CN.md)

| 项目 | 记录 |
|---|---|
| 日期 | 2026-12-04 |
| 模型 | Qwen4-35B-A3B Ultra + PLE Q8_0 / GGUF Q8_0 |
| 引擎 | Strata Metal, Splash 1.7.6 |
| 推理位置 | local |
| 推理主机硬件 | Apple M5 Max, 40-core GPU, 128 GiB unified memory |
| 实验时系统 | macOS 27.2.1 (26B131) |

Qwen4-35B-A3B 在 Strata 和 Splash 的 128K、256K、512K 对照，以及视觉、工具调用和 Pi 单页任务。

[完整报告](../originals/2026-12-04-qwen4-ultra-q8-strata-context_CN.md)
