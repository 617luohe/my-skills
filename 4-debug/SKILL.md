---
name: 4-debug
description: >-
  难 bug、性能回退、间歇失败。
  触发：debug、性能回退、间歇失败。
---

# 4-debug

诊断难 bug 和性能回退。单行、原因已经明确的修改直接改，不进入本技能。

## 步骤

1. 打开用户主目录 `.cursor/skills-library/diagnosing-bugs/SKILL.md`（本仓库副本：`core/diagnosing-bugs/SKILL.md`），按它的阶段做完。
2. 写修复的回归测试时，打开 `.cursor/skills-library/tdd/SKILL.md`（副本：`core/tdd/SKILL.md`）。
3. 改动留在工作区，交给 `/3-review`。用户要求保存后，再打开 `/5-git`。

堆在外面、还没整理的 issue，先打开 `.cursor/skills-library/triage/SKILL.md`（副本：`core/triage/SKILL.md`）。

## 完成标准

- diagnosing-bugs 的阶段已经走完，或写明跳过哪一阶段以及依据。
- 修复带有回归测试，或写明等价验证。
- 改动还没提交。
