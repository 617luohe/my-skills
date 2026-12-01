---
name: 1-plan
description: >-
  规划功能：按方案确定程度分流到追问、领域建模、原型、spec、tickets。
  触发：规划、设计方案、写 PRD/spec、拆任务、方案未定。
---

# 1-plan

功能层薄壳。只路由与串联，纪律在核心技能。

## 分流

1. **念头未定 / 要压测思路** → 有工作目录用 `/grill-with-docs`，否则 `/grill-me`（底层都是 `/grilling`）
2. **领域语言模糊** → `/domain-modeling`
3. **纸上说不清（状态机 / UI）** → `/prototype`；跨目录用 `/handoff`
4. **已想清、要成文** → `/to-spec`
5. **多会话建造** → `/to-spec` 后 `/to-tickets`
6. **巨大模糊工程** → `/wayfinder`，雾散后再 `/to-spec`

## 完成标准

- 小改：关键决策已对齐，可直接进 `/2-implement`
- 中大：有可执行 spec，或 tickets + 阻塞边已声明
- 产出路径遵循核心技能约定（如 `GLOSSARY.md`、tracker、`.scratch/`）

## 边界

不实现代码。实现 → `/2-implement`。审查 → `/3-review`。
