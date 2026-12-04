#!/usr/bin/env python3
"""Validate the skill package structure and frontmatter.

Usage: python3 scripts/selfcheck.py [--skill-dir PATH]
Exit 0 on success, 1 on any failure.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    "SKILL.md",
    "VERSION",
    "CHANGELOG.md",
    "config/defaults.json",
    "config/languages.json",
    "config/source-tags.json",
    "config/ipc-profiles.json",
    "templates/guideline-outline.md",
    "templates/parameter-table.md",
    "templates/footer-snippet.md",
    "templates/html-print.css",
    "references/source-hierarchy.md",
    "references/extraction-playbook.md",
    "references/html-print-spec.md",
    "references/adversarial-review.md",
    "scripts/extract_attachments.py",
    "scripts/render_html.py",
    "scripts/verify_consistency.py",
    "scripts/selfcheck.py",
    "scripts/build_whitepaper.py",
    "examples/sjf1001-jumper-wire-pip/README.md",
]

BANNED_IN_SKILL_MD = ["revolutionary", "best-in-class", "game-changing"]


def check(skill_dir: Path) -> list[str]:
    errors: list[str] = []

    missing = [f for f in REQUIRED_FILES if not (skill_dir / f).is_file()]
    if missing:
        errors.append("Missing required files: " + ", ".join(missing))

    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", skill_md, re.S)
    if not m:
        errors.append("SKILL.md has no YAML frontmatter")
    else:
        fm = m.group(1)
        if 'name: smthelp-trilingual-tech-whitepaper' not in fm:
            errors.append("SKILL.md name mismatch")
        vm = re.search(r"version:\s*([0-9]+\.[0-9]+\.[0-9]+)", fm)
        if not vm:
            errors.append("SKILL.md metadata.version missing")
        else:
            version_file = (skill_dir / "VERSION").read_text(encoding="utf-8").strip()
            if version_file != vm.group(1):
                errors.append(
                    f"VERSION ({version_file}) != SKILL.md version ({vm.group(1)})"
                )

    for word in BANNED_IN_SKILL_MD:
        if word in skill_md.lower():
            errors.append(f"Banned word in SKILL.md: {word}")

    for cfg in ("defaults.json", "languages.json", "source-tags.json", "ipc-profiles.json"):
        path = skill_dir / "config" / cfg
        if not path.is_file():
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in config/{cfg}: {exc}")

    css = (skill_dir / "templates" / "html-print.css").read_text(encoding="utf-8")
    for token in ("#90C641", "#0AA5A5", "@page", "table-header-group", "page-break-inside:avoid"):
        if token not in css:
            errors.append(f"html-print.css missing token: {token}")

    changelog = (skill_dir / "CHANGELOG.md").read_text(encoding="utf-8")
    if "[1.0.0]" not in changelog:
        errors.append("CHANGELOG.md has no 1.0.0 entry")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--skill-dir",
        default=str(Path(__file__).resolve().parent.parent),
        help="Path to the skill directory (default: parent of scripts/)",
    )
    args = parser.parse_args()
    skill_dir = Path(args.skill_dir).resolve()
    errors = check(skill_dir)
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print(f"OK: {skill_dir.name} structure valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
