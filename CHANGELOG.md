# Changelog

## 5.2.1 — 2026-12-23

- `validate_skills.py` 校验顶层入口只允许 `luohe`、`neat-freak`、`codify`；`README.md` 删除重复的入口说明与 frontmatter 统计。
- 修正 `sync_core.py` 上游快照路径为 `references/mattpocock-skills`，写 `UPSTREAM.lock` 固定 LF；按 pin 重同步 `core/`、`neat-freak/SKILL.md` 与 eval fixture 的占位 `.env`（`.gitignore` 放行该路径）。
- README 收敛为唯一命令清单并删去对脚本行为的复述；根仓 README 修正 `references/` 目录名并指向本文件。

## 5.2.0 — 2026-12-23

- 新增平级入口 `codify`：盘点面向 agent 的文本，先核对并处理与代码矛盾处、删除重复项，可执行规则转成 lint/类型/测试/CI，代码里没有的判断性决定用逐条探针、预注册盲法消融验证后才保留。
- `luohe` 路由表与路由 eval 增加 `codify`；CI、README、架构文档同步入口数量与校验命令。

## 5.1.0 — 2026-12-16

- 保持 `luohe` 简洁入口结构不变：修正已安装路径为 `~/.skills-manager/skills/<name>/SKILL.md`，补一句“原版正文是唯一规则”。
- 新增 `luohe/evals/` 路由 eval 与结构校验；`validate_skills.py` 增加路由覆盖、死引用、双上游 pin 校验并修复 CRLF 检测；CI 增加 eval 校验。
- `sync_core.py` 保留 `khazix-skills(neat-freak)` pin，同步统一 LF。
- 架构文档补三层结构与效率度量。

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
