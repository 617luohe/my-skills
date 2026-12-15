# Changelog

## 5.0.0 — 2026-12-15

- 删除 `0-claude`、`1-plan` … `6-sum` 功能壳与 `scripts/deploy_cursor.py`：`luohe` 直接调度 `core/` 原版技能，不再经过壳。
- 删除 `skills-manifest.yaml`：技能发现回到目录本身；校验脚本直接扫描 `luohe`、`neat-freak`、`core/*`。
- 删除误提交的 `.skills-manager/` 运行时数据并加入 `.gitignore`。
- 仅保留 `luohe`（原 `0-router`）、`neat-freak`（原 `0-neat-freak`）两个用户入口；`core/*` 保持原版不改编。

## 4.1.0 — 2026-12-01

- 路由器只在「不知道用哪个技能」时进入。单文件或单模块的明确修改直接做，不进规划和实施。
- 审查只留 `3-review`，难 bug 只留 `4-debug`，TDD 纪律由 `2-implement` / `4-debug` 按路径打开。`code-review`、`diagnosing-bugs`、`tdd`、`to-spec`、`to-tickets`、`grill-me` 改为 user，不作为自动入口。
- `scripts/deploy_cursor.py` 更新五个壳，并用 skills-manager 把重复核心移出 Default 预设的自动清单。

## 4.0.0 — 2026-12-01

- 重构为三层体系：`0-router` / `0-claude` / `0-neat-freak`，功能壳 `1-plan` … `6-sum`，`core/*` mattpocock 原版。
- 移除旧 vocabulary 改编层、my-note、dialectic、vision、voice、understanding-ladder 等冗余技能。
- 上游 pin 见 `core/UPSTREAM.lock`。
