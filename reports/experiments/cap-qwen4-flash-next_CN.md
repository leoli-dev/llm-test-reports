# Qwen4 对 Flash Next 的 Splash 本机基准

[English](cap-qwen4-flash-next.md) | [简体中文](cap-qwen4-flash-next_CN.md)

| 项目 | 记录 |
|---|---|
| 日期 | 2026-12-06 |
| 模型 | Qwen4-35B-A3B Q8_0 / Qwen3.8-Flash-Next UD-IQ4_XS |
| 引擎 | Splash |
| 推理位置 | local |
| 推理主机硬件 | Apple M5 Max / 128 GiB 统一内存 |
| 实验时系统 | macOS 27.2.1（26B131），arm64 |

Splash 1.7.7 九题对照。Qwen4 原基准得 750/900，Flash Next 得 734/900。三方代码评审均分分别为 84.75 与 86.20。

[完整报告](../originals/2026-12-06-qwen4-flash-next-splash_CN.md)

每个模型每题各运行一次。两份数学答卷均为空。原始源码需具备仓库访问权限。

## 参考链接

[项目源码（私有）](https://github.com/leoli-dev/qwen4-35b-vs-qwen38-flash-next/tree/c2d29eacc91d8eb67cc2c23f3eb928ff6f065722) · [独立 GitHub Pages 报告](https://leoli-dev.github.io/qwen4-35b-vs-qwen38-flash-next-report/)
