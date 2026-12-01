# my-skills 4.1

个人 skills 体系。三层结构：

| 层 | 路径 | 职责 |
| --- | --- | --- |
| L0 路由/环境 | `0-router` `0-claude` `0-neat-freak` | 入口路由、规则初始化、知识防膨胀 |
| L1 功能薄壳 | `1-plan` … `6-sum` | 串联主流程，不内嵌纪律 |
| L2 核心 | `core/*` | mattpocock 原版 skills（只同步、不改编） |

## 怎么用

目标清楚就直接说。只有不知道该用哪个技能时，才走 `/0-router`。
审查走 `/3-review`，难 bug 走 `/4-debug`，多文件实现走 `/2-implement`。
`tdd`、`code-review`、`diagnosing-bugs` 不进自动清单，由这些壳按文件路径打开。

```
单文件或单模块、方案已定 → 直接做 → /5-git
多文件、方案未定 → /1-plan → /2-implement → /3-review → /5-git → /6-sum
多文件、方案已定 → /2-implement → /3-review → /5-git
知识对齐 / 防膨胀 → /0-neat-freak
新项目规则内核 → /0-claude
```

## 同步上游核心

父仓先更新 `references/skills`，再：

```powershell
python scripts/sync_core.py
python scripts/validate_skills.py
python scripts/deploy_cursor.py
```

`core/UPSTREAM.lock` 记录 pin。

## 校验

```powershell
pip install pyyaml   # 可选，没有也能做基础校验
python scripts/validate_skills.py
```

## 分发

改这里 → commit。本机要生效时再跑 `python scripts/deploy_cursor.py`。
自动清单用壳的名字，例如 `/0-router`、`/3-review`。`tdd` 和 `code-review` 留在用户主目录 `.skills-manager/skills/`，不进自动清单。
