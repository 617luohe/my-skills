#!/usr/bin/env python3
"""Sync my-skills/core from references/skills (mattpocock originals)."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
REF = REPO / "references" / "skills"
CORE = ROOT / "core"
LOCK = CORE / "UPSTREAM.lock"

ENGINEERING = [
    "code-review",
    "codebase-design",
    "diagnosing-bugs",
    "domain-modeling",
    "grill-with-docs",
    "implement",
    "implement-spec",
    "improve-codebase-architecture",
    "pr",
    "prototype",
    "research",
    "retro",
    "setup-matt-pocock-skills",
    "tdd",
    "to-spec",
    "to-tickets",
    "triage",
    "wayfinder",
    "wizard",
]
PRODUCTIVITY = [
    "grill-me",
    "grilling",
    "handoff",
    "teach",
    "to-questionnaire",
    "wait-what",
    "writing-for-agents",
]


def git_head(path: Path) -> str:
    return subprocess.check_output(
        ["git", "-c", f"safe.directory={path}", "-C", str(path), "rev-parse", "HEAD"],
        text=True,
    ).strip()


def sync(dry_run: bool) -> None:
    if not REF.exists():
        raise SystemExit(f"missing upstream checkout: {REF}")

    pairs: list[tuple[Path, Path]] = []
    for name in ENGINEERING:
        pairs.append((REF / "skills" / "engineering" / name, CORE / name))
    for name in PRODUCTIVITY:
        pairs.append((REF / "skills" / "productivity" / name, CORE / name))

    for src, dest in pairs:
        if not src.is_dir():
            raise SystemExit(f"missing upstream skill: {src}")
        print(f"{'DRY ' if dry_run else ''}{src} -> {dest}")
        if dry_run:
            continue
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(src, dest)

    if dry_run:
        return

    matt = git_head(REF)
    LOCK.write_text(
        f"mattpocock/skills={matt}\nsynced={date.today().isoformat()}\n",
        encoding="utf-8",
    )
    print(f"wrote {LOCK} ({matt[:12]})")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    sync(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
