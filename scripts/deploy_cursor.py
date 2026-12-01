#!/usr/bin/env python3
"""Install the pipeline shells Cursor should list, and park hidden cores aside.

Catalog: %USERPROFILE%/.cursor/skills/<name>/SKILL.md
Library: %USERPROFILE%/.cursor/skills-library/<name>/

Does not overwrite skills that are outside these two lists.
"""

from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = Path.home()
CATALOG = HOME / ".cursor" / "skills"
LIBRARY = HOME / ".cursor" / "skills-library"

SHELLS = ["0-router", "1-plan", "2-implement", "3-review", "4-debug"]
CORES = [
    "code-review",
    "diagnosing-bugs",
    "tdd",
    "grill-me",
    "grill-with-docs",
    "to-spec",
    "to-tickets",
    "implement-spec",
    "wayfinder",
    "triage",
]


def copy_skill(src: Path, dest: Path) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(
        src,
        dest,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache"),
    )


def main() -> None:
    LIBRARY.mkdir(parents=True, exist_ok=True)
    for name in SHELLS:
        src = ROOT / name
        if not (src / "SKILL.md").is_file():
            raise SystemExit(f"missing shell: {src}")
        copy_skill(src, CATALOG / name)
        print(f"catalog {name}")

    for name in CORES:
        src = ROOT / "core" / name
        if not (src / "SKILL.md").is_file():
            raise SystemExit(f"missing core: {src}")
        copy_skill(src, LIBRARY / name)
        print(f"library {name}")
        stale = CATALOG / name
        if stale.exists():
            shutil.rmtree(stale)
            print(f"removed catalog door {name}")


if __name__ == "__main__":
    main()
