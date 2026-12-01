---
name: 5-git
description: >-
  Git 版本管理：提交、分支、同步、回滚。
  触发：commit、push、分支、同步远程、回滚。
---

# 5-git

本地功能层。mattpocock 核心不含通用 git 流程；本技能只做安全、可验证的 git 操作。

## 原则

- 用户没点名提交就不要 commit
- 不改 git config；不做 force push 到 main/master（除非用户明确要求并已警告）
- 不跳过 hooks，除非用户明确要求
- 推送仅在用户明确要求时执行

## 常用路径

1. **保存**：`status` + `diff` + `log` 风格对齐 → stage → commit
2. **同步**：`fetch` / `pull --ff-only` / `push -u`
3. **分支**：从最新基线开分支；命名简短表意
4. **回滚**：优先可逆操作；破坏性动作先说明再执行

写 PR 时加载 `/pr`。

## 边界

代码没做完先别为了“干净”硬提交。审查未过且用户要审完再提时，先 `/3-review`。
