---
name: 2-implement
description: >-
  已有 spec 或任务清单，且会改到多个文件时，按 TDD 实现。用户明确要求 test-first 或 red-green-refactor 时也用。
  触发：按清单实现、按 spec 落地、test-first。
---

# 2-implement

按已有 spec 或任务清单实现。单文件、意图明确的修改不进入本技能。

核心 `tdd` 在用户主目录 `.skills-manager/skills/tdd/SKILL.md`。没有该目录时，打开本仓库 `core/tdd/SKILL.md`。

## 步骤

1. 读 spec 或任务清单，写下验收标准，以及这次允许修改的范围。
2. 打开核心 `tdd`，按红-绿-重构做。一次只做一块。有阻塞关系时，先做没有未完成前置的那一块。
3. 接口怎么划分还没定时，先打开 `/codebase-design`，定完再回到第 2 步。
4. 跑这个项目自己的测试和类型检查。
5. 改动留在工作区，交给 `/3-review`。用户要求保存后，再打开 `/5-git`。

## 完成标准

- 约定好的检查是绿的，或已写明哪一条没跑以及原因。
- 改动还没提交，并且已经交给 `/3-review`；用户没要求保存时不打开 `/5-git`。
