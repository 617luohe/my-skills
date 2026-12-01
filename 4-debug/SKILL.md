---
name: 4-debug
description: >-
  难 bug 与性能回归的纪律化诊断，修复带回归测试。
  触发：debug、diagnose、修不掉、间歇失败、性能回退。
---

# 4-debug

功能层薄壳。加载并遵循 `/diagnosing-bugs`；修复循环用 `/tdd`。

## 流程

1. 建立 tight feedback loop（一条命令稳定复现红）
2. 按 `/diagnosing-bugs` 推进假设与验证
3. 修复 + 回归测试（`/tdd`）
4. 交 `/3-review`；同会话可考虑 `/retro` 问如何预防

## 边界

外部涌入、未整理的 issue 堆 → 先 `/triage`。方案级重做 → `/1-plan`。
