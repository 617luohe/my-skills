# my-skills v5

极简个人 skills 体系：两个用户入口 + 原版核心库。

| 路径 | 角色 |
| --- | --- |
| `0-router` | 任务入口：直接做，或调度到一个 `core/` 原版技能 |
| `0-neat-freak` | 知识收尾：文档、规则、记忆对齐现状，防膨胀 |
| `core/*` | mattpocock 原版 skills（只同步、不改编） |

## 怎么用

大多数任务直接说需求。方案未定、跨文件或需要专项流程时，由 `0-router` 分流到 `core/` 对应原版。知识收尾用 `0-neat-freak`。

只有 `0-router` 和 `0-neat-freak` 是面向用户的自动入口；`core/*` 由 `0-router` 按路径打开，不单独暴露，避免重复和 token 占用。

## 同步上游核心

父仓先更新 `references/skills`，再：

```powershell
python scripts/sync_core.py
python scripts/validate_skills.py
```

`core/UPSTREAM.lock` 记录 pin。

## 分发

改这里 → commit / push `617luohe/my-skills` → skills-manager 拉取。核心正文按 `core/<name>/SKILL.md` 打开。
