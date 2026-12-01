---
name: 3-review
description: >-
  审查一份已经存在的 diff。
  触发：审查改动、review。
---

# 3-review

审查已有改动。难 bug 的定位交给 `/4-debug`。

核心 `code-review` 在用户主目录 `.skills-manager/skills/code-review/SKILL.md`。没有该目录时，打开本仓库 `core/code-review/SKILL.md`。

## 步骤

1. 记下基点：用户给的 commit、branch、tag，或远端默认分支。没给就问一个。
2. 打开核心 `code-review`，按其中的 Standards 与 Spec 两轴审查。
3. 用一句话给出通过或不通过，并列出要改的点。
4. 不通过就回到 `/2-implement` 或 `/4-debug`。通过后，用户要求保存时才打开 `/5-git`。

模块接口、seam、加深机会交给 `/codebase-design`，不在本技能里展开。

## 完成标准

- 基点已写明。
- 两轴都有结论，并有一句通过或不通过。
