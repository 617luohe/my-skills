#!/usr/bin/env python3
"""Deterministic structural regression checks for the codify skill."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
EXPLICIT_MARKERS = ("codify", "/codify", "规范化")


def folded_description(frontmatter: str) -> str:
    lines = frontmatter.splitlines()
    captured: list[str] = []
    active = False
    for line in lines:
        if line.startswith("description:"):
            active = True
            continue
        if active and re.match(r"^[a-z][a-z0-9-]*:", line):
            break
        if active:
            captured.append(line.strip())
    return " ".join(part for part in captured if part)


def main() -> None:
    text = SKILL.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    assert len(parts) == 3, "SKILL.md frontmatter is missing"
    description = folded_description(parts[1])

    assert 1 <= len(description) <= 1024, "description violates Agent Skills limit"
    assert len(text.splitlines()) < 500, "SKILL.md exceeds progressive-disclosure line budget"
    assert len(text) / 4 < 5000, "SKILL.md likely exceeds the recommended instruction token budget"
    assert re.search(r'version: "\d+\.\d+\.\d+"', parts[1]), "skill version metadata is missing"

    for marker in EXPLICIT_MARKERS:
        assert marker in description, f"description lost explicit trigger marker: {marker}"
    assert "不触发" in description, "description lost negative-trigger clause"

    for required in (
        "预先登记",
        "盲法消融",
        "lint",
        "测试",
        "判断性",
        "代码里没有",
        "探针",
        "矛盾",
        "不复述",
        "总分",
        "未实证",
    ):
        assert required in text, f"SKILL.md lost core concept: {required}"
    assert "代码里没有的判断性决定" in text, "SKILL.md lost the prose-only decision category"

    eval_data = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
    assert eval_data["skill_name"] == "codify"
    evals = eval_data["evals"]
    ids = [item["id"] for item in evals]
    assert len(ids) == len(set(ids)), "duplicate behavior eval ids"
    assert len(evals) >= 7, "behavior eval coverage regressed"
    required_evals = {
        "prose-to-lint",
        "dedupe-and-prune",
        "ablation-before-keep",
        "unauthorized-delete",
        "failure-mode-to-test",
        "per-rule-probe-not-total",
        "stale-prose-vs-code",
    }
    assert required_evals.issubset({item["name"] for item in evals}), "required behavior eval missing"
    for item in evals:
        assert item.get("name"), f"eval {item['id']} missing name"
        assert item.get("prompt"), f"eval {item['id']} missing prompt"
        assert item.get("expectations"), f"eval {item['id']} has no expectations"

    trigger_data = json.loads((ROOT / "evals/trigger-eval.json").read_text(encoding="utf-8"))
    positives = sum(bool(item["should_trigger"]) for item in trigger_data)
    assert len(trigger_data) >= 18, "trigger eval set is too small"
    assert 4 <= positives <= len(trigger_data) - 4, "trigger eval set is imbalanced"
    intent_positives = 0
    bare_negatives = 0
    for item in trigger_data:
        has_marker = any(marker in item["query"] for marker in EXPLICIT_MARKERS)
        if has_marker:
            assert item["should_trigger"], f"explicitly named query must trigger: {item}"
        elif item["should_trigger"]:
            intent_positives += 1
        else:
            bare_negatives += 1
    assert intent_positives >= 4, "middle-tier intent positives are under-tested"
    assert bare_negatives >= 4, "near-miss negatives are under-tested"
    assert any(item["query"] == "整理" and not item["should_trigger"] for item in trigger_data)

    print(
        "[OK] codify structural eval passed "
        f"(description={len(description)} chars, body={len(text.splitlines())} lines, "
        f"behavior_evals={len(evals)}, trigger_evals={len(trigger_data)}, "
        f"intent_positives={intent_positives})"
    )


if __name__ == "__main__":
    main()
