# my-skills v4

个人 skills 体系。三层结构：

| 层 | 路径 | 职责 |
| --- | --- | --- |
| L0 路由/环境 | `0-router` `0-claude` `0-neat-freak` | 入口路由、规则初始化、知识防膨胀 |
| L1 功能薄壳 | `1-plan` … `6-sum` | 串联主流程，不内嵌纪律 |
| L2 核心 | `core/*` | mattpocock 原版 skills（只同步、不改编） |

## 怎么用

大多数时候说需求即可，让模型走 `/0-router` 自动分流。特殊需求再直调 `/tdd`、`/code-review` 等核心技能。

```
想法 → /1-plan → /2-implement → /3-review → /5-git → /6-sum
知识对齐 / 防膨胀 → /0-neat-freak
新项目规则内核 → /0-claude
```

## 同步上游核心

父仓先更新 `references/skills`，再：

```powershell
python my-skills/scripts/sync_core.py
python my-skills/scripts/validate_skills.py
```

`core/UPSTREAM.lock` 记录 pin。

## 校验

```powershell
pip install pyyaml   # 可选，没有也能做基础校验
python scripts/validate_skills.py
```

## 分发

改这里 → commit/push `617luohe/my-skills` → skills-manager 拉取。运行时 slash 名取路径末段（如 `/tdd`、`/0-router`）。
