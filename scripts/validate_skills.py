#!/usr/bin/env python3
"""Validate the v5 layout: top-level skills plus core/*."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
NAME_RE = re.compile(r"^name:\s*[\"']?([^\"'\n]+)[\"']?\s*$", re.MULTILINE)
DESC_RE = re.compile(r"^description:\s*", re.MULTILINE)


def skill_files() -> list[Path]:
    files = [p / "SKILL.md" for p in sorted(ROOT.iterdir()) if p.is_dir() and (p / "SKILL.md").is_file()]
    core = ROOT / "core"
    if core.is_dir():
        files += [p / "SKILL.md" for p in sorted(core.iterdir()) if p.is_dir() and (p / "SKILL.md").is_file()]
    return files


def validate() -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for skill_md in skill_files():
        rel = skill_md.relative_to(ROOT).as_posix()
        expected = skill_md.parent.name
        text = skill_md.read_text(encoding="utf-8")
        if "\r" in text:
            errors.append(f"CRLF in {rel}")
        if any(line.endswith((" ", "\t")) for line in text.splitlines()):
            errors.append(f"trailing whitespace in {rel}")
        m = FRONTMATTER_RE.match(text)
        if not m:
            errors.append(f"missing frontmatter: {rel}")
            continue
        fm = m.group(1)
        nm = NAME_RE.search(fm)
        if not nm:
            errors.append(f"frontmatter missing name: {rel}")
        else:
            name = nm.group(1).strip()
            if name != expected:
                errors.append(f"name mismatch in {rel}: {name!r} != {expected!r}")
            if name in seen:
                errors.append(f"duplicate skill name: {name}")
            seen.add(name)
        if not DESC_RE.search(fm):
            errors.append(f"frontmatter missing description: {rel}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    errors = validate()
    if args.json:
        print(json.dumps({"errors": errors, "ok": not errors, "skills": len(skill_files())}, ensure_ascii=False, indent=2))
    elif errors:
        print(f"{len(errors)} error(s):")
        for e in errors:
            print(f"  - {e}")
    else:
        print(f"ok ({len(skill_files())} skills)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
