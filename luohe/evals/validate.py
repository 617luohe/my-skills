#!/usr/bin/env python3
"""Deterministic structural checks for the luohe routing evals."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
EVALS = Path(__file__).resolve().parent / "routing-evals.json"
CATEGORIES = {"direct", "main-flow", "discipline", "on-ramp", "standalone", "closeout"}


def main() -> None:
    data = json.loads(EVALS.read_text(encoding="utf-8"))
    assert data.get("skill_name") == "luohe", "skill_name must be luohe"
    evals = data.get("evals")
    assert isinstance(evals, list) and evals, "evals must be a non-empty list"

    known = {p.name for p in (REPO / "core").iterdir() if (p / "SKILL.md").is_file()}
    known |= {p.name for p in REPO.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()}
    luohe_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")

    seen_ids: set[int] = set()
    seen_categories: set[str] = set()
    for case in evals:
        cid = case["id"]
        assert cid not in seen_ids, f"duplicate eval id: {cid}"
        seen_ids.add(cid)
        assert case.get("name"), f"eval {cid} missing name"
        assert case.get("prompt"), f"eval {cid} missing prompt"
        assert case.get("expectations"), f"eval {cid} missing expectations"
        category = case.get("category")
        assert category in CATEGORIES, f"eval {cid} bad category: {category}"
        seen_categories.add(category)
        route = case.get("expected_route")
        assert route == "direct" or route in known, f"eval {cid} unknown route: {route}"
        if route != "direct":
            assert route in luohe_text, f"eval {cid} route not mentioned in luohe SKILL.md: {route}"

    missing = CATEGORIES - seen_categories
    assert not missing, f"eval categories not covered: {sorted(missing)}"
    print(f"ok ({len(evals)} routing evals)")


if __name__ == "__main__":
    main()
