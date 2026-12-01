---
name: 2-implement
description: >-
  按 spec 或 tickets 实现：驱动 TDD，做完可交审查。
  触发：实现、开干、按任务开发、落地。
---

# 2-implement

功能层薄壳。

## 分流

- **单 ticket / 一块工作** → 加载 `/implement`（其内驱动 `/tdd`，完成后可交 `/code-review`）
- **整份 spec、愿并行** → `/implement-spec`
- **只要 test-first 纪律、无完整 spec** → 直接 `/tdd`
- **接口形状本身成问题** → 先查 `/codebase-design`

## 完成标准

- 约定 seam 上的测试为绿
- 类型检查与相关测试已跑
- 需要合流时改动可交 `/3-review`

## 边界

不重新规划需求 → `/1-plan`。不单独做 git 发布流程 → `/5-git`。
