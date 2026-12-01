---
name: 4-debug
description: >-
  难 bug、性能回退、间歇失败。
  触发：debug、性能回退、间歇失败。
---

# 4-debug

诊断难 bug 和性能回退。单行、原因已经明确的修改直接改，不进入本技能。

核心文件在用户主目录 `.skills-manager/skills/<name>/SKILL.md`。没有该目录时，打开本仓库 `core/<name>/SKILL.md`。

## 步骤

1. 打开核心 `diagnosing-bugs`，按它的阶段做完。
2. 写修复的回归测试时，打开核心 `tdd`。
3. 改动留在工作区，交给 `/3-review`。用户要求保存后，再打开 `/5-git`。

## 完成标准

- diagnosing-bugs 的阶段已经走完，或写明跳过哪一阶段以及依据。
- 修复带有回归测试，或写明等价验证。
- 改动还没提交。
