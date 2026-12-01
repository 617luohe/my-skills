---
name: 3-review
description: >-
  自固定基点审查改动：Standards + Spec 双轴。
  触发：review、审查、验收、看 PR、架构评估。
---

# 3-review

功能层薄壳。加载并遵循 `/code-review`。

## 用法

1. 确认基点（commit / branch / tag / merge-base）与来源 spec/issue（若有）
2. 调用 `/code-review`
3. 裁决未通过则回到 `/2-implement` 或 `/4-debug`；通过后可交 `/5-git`

架构评估（代码库健康）若目标是找 deepening 机会，改走 `/improve-codebase-architecture`。

## 边界

不替代难 bug 诊断 → `/4-debug`。不写知识库全局校准 → `/0-neat-freak`。
