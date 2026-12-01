---
name: 0-claude
description: >-
  用 Karpathy 四原则初始化或修复 CLAUDE.md / AGENTS.md 小内核。
  触发：新项目协作规则、初始化 CLAUDE、补齐规则块、AGENTS 指针。
---

# 0-claude

只维护最小内核：工作哲学 + 记忆约定。路由不进规则文件，完整路由在 `/0-router`。

**唯一模板源**：[`references/template.md`](references/template.md)。改规则正文只改模板。

## 规则块

| 块 | 检测 H2 | 说明 |
| --- | --- | --- |
| 工作哲学 | `## 工作哲学` | 称呼 + Karpathy 四原则 |
| 记忆约定 | `## 记忆约定` | 触发 / 写入 / 检索 / 边界 |

## 流程

### A：无 CLAUDE.md

读模板 → 替换 `{project-name}` → 写 `./CLAUDE.md` → 按需写 AGENTS 指针（[`references/agents-pointer.md`](references/agents-pointer.md)）。

### B：已有 CLAUDE.md

1. 删模板外的 Fat 块（路由表、本项目配置长文、历史叙事）。
2. 缺块则从模板注入（顺序：工作哲学 → 记忆约定）。
3. 两块齐全且无 Fat → 报告无需改动。

### AGENTS.md

- 已有与 CLAUDE.md 内容平行的第二份 → 收敛为指针，不双源维护。
- 仅需跨宿主兼容时写指针文件，不复制正文。

## 边界

- 不做知识库全局校准 → `/0-neat-freak`
- 不写技能路由表 → `/0-router`
- 不把机制细节塞进 CLAUDE.md；细节进 docs
