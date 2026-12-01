#!/usr/bin/env python3
"""Minimal skill repo validator for v4 layout."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
NAME_RE = re.compile(r"^name:\s*[\"']?([^\"'\n]+)[\"']?\s*$", re.MULTILINE)
DESC_RE = re.compile(r"^description:\s*", re.MULTILINE)


def load_manifest() -> list[dict]:
    path = ROOT / "skills-manifest.yaml"
    text = path.read_text(encoding="utf-8")
    if yaml is not None:
        data = yaml.safe_load(text)
        return list(data.get("skills") or [])

    # Minimal fallback without PyYAML: name/path pairs only
    skills: list[dict] = []
    current: dict | None = None
    for line in text.splitlines():
        if line.startswith("  - name:"):
            if current:
                skills.append(current)
            current = {"name": line.split(":", 1)[1].strip()}
        elif current is not None and line.startswith("    path:"):
            current["path"] = line.split(":", 1)[1].strip()
    if current:
        skills.append(current)
    return skills


def validate() -> list[str]:
    errors: list[str] = []
    skills = load_manifest()
    seen_names: set[str] = set()
    seen_paths: set[str] = set()

    for entry in skills:
        name = entry.get("name")
        rel = entry.get("path")
        if not name or not rel:
            errors.append(f"manifest entry missing name/path: {entry}")
            continue
        if name in seen_names:
            errors.append(f"duplicate manifest name: {name}")
        seen_names.add(name)
        if rel in seen_paths:
            errors.append(f"duplicate manifest path: {rel}")
        seen_paths.add(rel)

        skill_dir = ROOT / rel
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"missing SKILL.md for {name}: {skill_md}")
            continue

        text = skill_md.read_text(encoding="utf-8")
        if "\r" in text:
            errors.append(f"CRLF in {skill_md.relative_to(ROOT)}")
        m = FRONTMATTER_RE.match(text)
        if not m:
            errors.append(f"missing frontmatter: {skill_md.relative_to(ROOT)}")
            continue
        fm = m.group(1)
        nm = NAME_RE.search(fm)
        if not nm:
            errors.append(f"frontmatter missing name: {skill_md.relative_to(ROOT)}")
        elif nm.group(1).strip() != Path(rel).name and nm.group(1).strip() != name.split("/")[-1]:
            # allow path basename or full manifest leaf
            leaf = name.split("/")[-1]
            if nm.group(1).strip() not in {leaf, Path(rel).name}:
                errors.append(
                    f"name mismatch for {name}: frontmatter={nm.group(1).strip()!r}"
                )
        if not DESC_RE.search(fm):
            errors.append(f"frontmatter missing description: {skill_md.relative_to(ROOT)}")

        for dep in entry.get("dependencies") or []:
            if dep not in seen_names and dep not in {s.get("name") for s in skills}:
                errors.append(f"{name} dependency not in manifest: {dep}")

    # orphan SKILL.md under managed roots
    managed_roots = ["0-router", "0-claude", "0-neat-freak", "1-plan", "2-implement", "3-review", "4-debug", "5-git", "6-sum", "core"]
    for root_name in managed_roots:
        root = ROOT / root_name
        if not root.exists():
            continue
        for skill_md in root.rglob("SKILL.md"):
            rel = skill_md.parent.relative_to(ROOT).as_posix()
            # core/*/SKILL.md or top-level skill
            if root_name == "core":
                # only one level under core
                if skill_md.parent.parent != root:
                    continue
            elif skill_md.parent != root:
                continue
            if rel not in seen_paths:
                errors.append(f"SKILL.md not in manifest: {rel}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    errors = validate()
    if args.json:
        import json

        print(json.dumps({"errors": errors, "ok": not errors}, ensure_ascii=False, indent=2))
    else:
        if errors:
            print(f"{len(errors)} error(s):")
            for e in errors:
                print(f"  - {e}")
        else:
            print("ok")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
