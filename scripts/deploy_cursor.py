#!/usr/bin/env python3
"""Publish the five pipeline shells and take duplicate doors off the catalog.

Cursor reads ~/.cursor/skills. On this machine those entries are junctions into
~/.skills-manager/skills. This script updates the shell files in place, then
asks skills-manager to drop the duplicate cores from the Default preset.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = Path.home()
CATALOG = HOME / ".cursor" / "skills"
CLI = HOME / ".skills-manager" / "bin" / "skills-manager-cli.exe"

SHELLS = ["0-router", "1-plan", "2-implement", "3-review", "4-debug"]
HIDE = [
    "code-review",
    "diagnosing-bugs",
    "tdd",
    "grill-me",
    "to-spec",
    "to-tickets",
]
AGENTS = [
    "cursor",
    "claude_code",
    "codex",
    "opencode",
    "github_copilot",
    "deepseek_harness",
]


def install_shell(name: str) -> None:
    src = ROOT / name / "SKILL.md"
    if not src.is_file():
        raise SystemExit(f"missing shell: {src}")
    dest_dir = CATALOG / name
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest_dir / "SKILL.md")
    print(f"updated {dest_dir / 'SKILL.md'}")


def hide_duplicates() -> None:
    if not CLI.is_file():
        print(f"skills-manager not found at {CLI}; catalog links were left as they are")
        return
    remove = subprocess.run(
        [str(CLI), "presets", "remove-skill", "Default", *HIDE],
        check=False,
    )
    print(f"remove-skill exit {remove.returncode}")
    for agent in AGENTS:
        result = subprocess.run(
            [str(CLI), "skills", "undeploy", "--agent", agent, *HIDE],
            check=False,
        )
        print(f"undeploy {agent} exit {result.returncode}")


def main() -> None:
    for name in SHELLS:
        install_shell(name)
    hide_duplicates()


if __name__ == "__main__":
    main()
