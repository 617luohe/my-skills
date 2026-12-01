---
name: 1-plan
description: >-
  方案还没定，或要把已有共识写成 spec、拆成任务。
  触发：规划、方案未定、写 spec、拆任务。
---

# 1-plan

只做规划。不改业务代码，不提交。

## 分流

1. **念头未定** → 打开 `/grilling`，追问到能拍板。
2. **追问时还要写下 ADR 和术语表** → 打开用户主目录 `.cursor/skills-library/grill-with-docs/SKILL.md`（本仓库副本：`core/grill-with-docs/SKILL.md`）。
3. **领域词模糊** → 打开 `/domain-modeling`。
4. **状态或界面在纸上定不下来** → 打开 `/prototype`。
5. **共识已经够，要写成 spec** → 打开 `.cursor/skills-library/to-spec/SKILL.md`（副本：`core/to-spec/SKILL.md`）。
6. **spec 要拆成可执行任务** → 打开 `.cursor/skills-library/to-tickets/SKILL.md`（副本：`core/to-tickets/SKILL.md`）。
7. **一次会话放不下的大地图** → 打开 `.cursor/skills-library/wayfinder/SKILL.md`（副本：`core/wayfinder/SKILL.md`），雾散后再走第 5 步。

单文件、意图已经明确的修改：停止规划，直接改。多文件且方案已定：把 spec 或任务清单交给 `/2-implement`。

## 完成标准

- 用户确认了下一步：直接改，或已经有 spec，或已经有任务清单。
- 本技能没有改业务代码，也没有提交。
