---
name: luohe
description: >-
  任务入口：不知道用哪个技能时先读，把任务送到原版核心技能；目标明确的简单修改直接做。
  触发：路由、选路径、不知道用哪个技能、方案未定。
---

# luohe

用户只需找你；你只决定下一步。战略上藐视任务，战术上重视原版：简单明确的直接做；需要方法时按下表只打开一个原版 `SKILL.md`，正文以它为唯一规则。

打开核心：本仓库 `core/<name>/SKILL.md`；已安装时 `~/.skills-manager/skills/<name>/SKILL.md`。

## 先判规模

单文件或单模块、方案已定、容易撤销 → 直接做，不读技能。多文件或方案未定 → 按下表只选一个入口。

## 按意图分流

| 意图 | 打开（core 原版） |
| --- | --- |
| 压测想法 / 追问需求 / 一次会话装不下 | `grilling` / `grill-me` / `grill-with-docs` / `wayfinder` |
| 术语、GLOSSARY、ADR | `domain-modeling` |
| 一次性验证状态或界面 | `prototype` |
| 写成 spec / 拆 tasks | `to-spec` → `to-tickets` |
| 外部 issue / PR 分诊 | `triage` |
| 按 spec/ticket 实现 | `implement-spec` / `implement`；test-first 用 `tdd` |
| 审查已有 diff / PR | `code-review` |
| 难 bug、性能回退、间歇失败 | `diagnosing-bugs` |
| 模块接口 / 架构加深 | `codebase-design` / `improve-codebase-architecture` |
| 研究查证并沉淀 | `research` |
| 写 PR 描述 | `pr` |
| 写 skill / AGENTS.md / CLAUDE.md | `writing-for-agents` |
| 只有人能做的配置 / 凭据 | `wizard` |
| 交接 / 给别人填的问卷 | `handoff` / `to-questionnaire` |
| 复盘 / 教学 / 对话没接上 | `retro` / `teach` / `wait-what` |
| 首次配置本套工程流 | `setup-matt-pocock-skills` |
| 文档、规则、记忆与代码不一致 | `neat-freak` |
| 规则/文档机制化、判断性文本保留验证 | `codify` |

## 边界

- 只选一个入口；信息不足时只问一个最能区分的问题。
- 打开原版后照它的规则走，本文件不复述。
- 用户没明确要求不 commit、不 push；不 force push 主分支。
