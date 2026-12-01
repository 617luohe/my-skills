---
name: 0-router
description: >-
  只在用户还没决定用哪个技能时加载。
  触发：不知道用哪个技能。
---

# 0-router

本文件只回答「下一份要打开的技能是哪一个」。下游步骤留在那个技能里。

## 代码改动

先看规模。S 和 M 到此结束。

| 规模 | 判定 | 下一份技能 |
| --- | --- | --- |
| S | 单文件、无歧义、容易撤销 | 直接改。用户要求保存时再打开 `/5-git` |
| M | 单模块、方案已经明确 | 直接做。用户要求保存时再打开 `/5-git` |
| L | 多文件、方案已定、有行为变化 | `/2-implement` |
| XL | 多模块、方案未定 | `/1-plan` |

## 其他目标

按顺序命中一条就停：

1. 缺 `CLAUDE.md` 或 `AGENTS.md`，或只要小内核 → `/0-claude`
2. 文档、规则、记忆和代码不一致，或点名洁癖 → `/0-neat-freak`
3. 难 bug、性能回退、间歇失败 → `/4-debug`
4. 审查已经存在的 diff → `/3-review`
5. 提交、分支、同步、回滚 → `/5-git`
6. 只沉淀这次会话 → `/6-sum`
7. 方案未定，或要写成 spec、拆成任务 → `/1-plan`
8. 写给 agent 的文档 → `/writing-for-agents`
9. 只有人能做的配置、凭据、迁移 → `/wizard`
10. 用户要追问、压测一个想法 → `/grilling`
11. 术语、GLOSSARY 或 ADR → `/domain-modeling`
12. 用一次性原型验证状态或界面 → `/prototype`
13. 模块接口、seam、加深 → `/codebase-design`

都不中时，只问一个最能区分的问题。

## 核心文件

`code-review`、`diagnosing-bugs`、`tdd`、`to-spec`、`to-tickets` 没有自动入口。打开用户主目录 `.skills-manager/skills/<name>/SKILL.md`。本仓库同一份在 `core/<name>/SKILL.md`。本机有 skills-manager 时打开前一份。

## 完成标准

- 已选定上表中的一个下一步，或已判定为直接改。
- S 和 M 没有进入 `/1-plan` 或 `/2-implement`。
