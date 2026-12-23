# my-skills v5.2

极简个人 skills 体系：用户入口 + 原版核心库。

| 路径 | 角色 |
| --- | --- |
| `luohe` | 任务入口：直接做，或调度到一个 `core/` 原版技能 |
| `neat-freak` | 知识收尾：文档、规则、记忆对齐现状，防膨胀 |
| `codify` | 文本机制化：重复/可执行规则转成 lint、类型、测试、CI，保留前做盲法消融 |
| `core/*` | mattpocock 原版 skills（只同步、不改编） |

## 怎么用

大多数任务直接说需求。方案未定、跨文件或需要专项流程时，由 `luohe` 分流到 `core/` 对应原版。知识收尾用 `neat-freak`，规则/文档机制化用 `codify`。

面向用户只有 `luohe`、`neat-freak`、`codify` 三个入口。`core/*` 中 15 个流程技能由 `luohe` 按路径打开，11 个纪律技能（`tdd`、`code-review` 等）上游设计为模型可调用。

## 同步上游核心

父仓先更新 `references/skills`，再：

```powershell
python scripts/sync_core.py
python scripts/validate_skills.py
python luohe/evals/validate.py
python neat-freak/evals/validate.py
python codify/evals/validate.py
```

`core/UPSTREAM.lock` 记录两个上游 pin；`sync_core.py` 只刷新 mattpocock 与日期，保留 neat-freak 的 pin，并把换行统一为 LF。

## 分发

改这里 → commit / push `617luohe/my-skills` → skills-manager 拉取。核心正文在仓库内为 `core/<name>/SKILL.md`，已安装时为 `~/.skills-manager/skills/<name>/SKILL.md`。
