# Muse Glimmer 1.5 Q8 on Splash, nine local tasks

[English](cap-glimmer-15-q8.md) | [简体中文](cap-glimmer-15-q8_CN.md)

| Item | Record |
|---|---|
| Date | 2026-12-22 |
| Model | Meta Muse Glimmer 1.5 30B Q8_0 |
| Engine | Splash,Pi,DeepSeek Harness |
| Inference location | local |
| Inference hardware | MacBook Pro / Apple M5 Max / 18 CPU cores / 40 GPU cores / 128 GiB unified memory |
| Test-time OS | macOS 27.2.1 (26B131), arm64 |

One scored run per task across nine tasks. Glimmer scored 701/900. The performance record covers 363 completed requests and 3,780 host samples. Codex and Antigravity reviewed the code separately.

[Full report](../originals/2026-12-22-glimmer-15-q8-splash.md)

The Qwen baselines used Splash 1.7.7. This run used 1.9.1 and ego lite. The separate code review excludes Claude for all three models. Unity includes a separate first attempt interrupted by a host fault.
