# Changelog

## 4.1.0 — 2026-12-01

- 路由器只在「不知道用哪个技能」时进入。单文件或单模块的明确修改直接做，不进规划和实施。
- 审查只留 `3-review`，难 bug 只留 `4-debug`，TDD 纪律由 `2-implement` / `4-debug` 按路径打开。`code-review`、`diagnosing-bugs`、`tdd`、`to-spec`、`to-tickets`、`grill-me` 改为 user，不作为自动入口。
- `scripts/deploy_cursor.py` 更新五个壳，并用 skills-manager 把重复核心移出 Default 预设的自动清单。核心文件仍留在 `.skills-manager/skills/`。

## 4.0.0 — 2026-12-01

彻底重构为三层体系：

- **L0**：`0-router`（ask-matt 式路由，可模型触发）、`0-claude`（Karpathy 小内核）、`0-neat-freak`（上游原版）
- **L1**：`1-plan` … `6-sum` 功能薄壳，只串联不内嵌纪律
- **L2**：`core/*` vendoring mattpocock engineering + productivity 原版

移除旧 vocabulary 改编层、my-note、dialectic、vision、voice、understanding-ladder 等冗余技能。
上游 pin 见 `core/UPSTREAM.lock`。
