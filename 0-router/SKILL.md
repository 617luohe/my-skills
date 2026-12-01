---
name: 0-router
description: >-
  技能路由与编排入口。拿不准用哪个技能、复杂任务、或希望自动走主流程时先加载。
  触发：路由、选路径、不知道用哪个、怎么开始、自动化跑完。
---

# 0-router

先判意图，再送到一层薄壳或原版核心技能。本文件只写「去哪」，不写下游细则。读下游前先打开对应 `SKILL.md`。

大多数时候走主流程并自动串联；只有特殊需求才直调专用技能。

## 入口判定（自上而下，命中即停）

1. **环境初始化**：缺 `CLAUDE.md`/`AGENTS.md`，或只要 Karpathy 小内核 → `/0-claude`
2. **知识收尾 / 防膨胀**：文档、规则、记忆与代码不一致，或点名洁癖/`/neat` → `/0-neat-freak`
3. **图片理解 / 人类才能做的配置 / 写 skill 文档**：直调对应核心或宿主能力；写 skill → `/writing-for-agents`；人类配置 → `/wizard`
4. **Bug / 难复现 / 性能回退** → `/4-debug`
5. **审查既有 diff / PR / 架构评估** → `/3-review`
6. **Git 提交、分支、同步** → `/5-git`
7. **会话收尾沉淀（非全局知识校准）** → `/6-sum`
8. **方案未定或要规划** → `/1-plan`
9. **方案已定要落地** → `/2-implement`
10. **其余拿不准** → 问清一个最能区分的问题，再回到本表

## 主流程：idea → ship

对齐 mattpocock 主流程；功能层只做串联：

1. `/1-plan` 把念头压实（追问 → 必要时原型 → spec → tickets）
2. `/2-implement` 按 ticket/spec 落地（内部驱动 `/tdd`，收尾可交 review）
3. `/3-review` 双轴审查通过后再 `/5-git`
4. 需要沉淀本会话 → `/6-sum`；需要全局知识对齐 → `/0-neat-freak`

规模只影响深度，不改变顺序：

| 规模 | 判定 | 路径 |
| --- | --- | --- |
| S | 单文件、无歧义 | 直接改 → `/5-git` |
| M | 单模块、方案明确 | 直接做 → `/5-git` |
| L | 多文件、有行为变化 | `/1-plan` → `/2-implement` → `/3-review` → `/5-git` |
| XL | 多模块、方案未定 | `/1-plan`（可含 wayfinder）→ 授权 → `/2-implement` → `/3-review` → `/5-git` → `/6-sum` |

## On-ramps

- 外部涌入的 bug/请求堆 → `/triage`，再汇入 `/2-implement`
- 难 bug → `/4-debug`（`/diagnosing-bugs`），修完交 `/3-review`
- 巨大模糊工程 → `/wayfinder`，雾散后回 `/to-spec` → 主流程
- 代码库健康巡检 → `/improve-codebase-architecture`，产出想法再进 `/1-plan`

## 专用技能（特殊需求才直调）

核心层在 `core/`，原版正文为准。常用直调：`/grill-me`、`/grilling`、`/tdd`、`/code-review`、`/diagnosing-bugs`、`/domain-modeling`、`/codebase-design`、`/prototype`、`/handoff`、`/research`、`/retro`、`/pr`、`/wizard`、`/writing-for-agents`。

首次使用本库工程流前，可跑一次 `/setup-matt-pocock-skills`。

## 边界

- 不内嵌下游规则；冲突时以下游 `SKILL.md` 为准。
- `0-claude` 只初始化小内核；`0-neat-freak` 做减法与对齐；`6-sum` 只沉淀本会话。
- 信息不足时一次只问一个问题。
