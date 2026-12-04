#!/usr/bin/env python3
"""Orchestrator: scaffold a run, render HTML, verify parity, write changelog.

The agent still performs evidence extraction, first-principles decomposition,
adversarial review and prose composition. This script handles deterministic parts.

Usage:
  python3 build_whitepaper.py --out DIR [--prefix SLUG] [--html] [--combined] [--verify]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS = SKILL_DIR / "scripts"
CFG_PATH = SKILL_DIR / "config" / "defaults.json"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, help="Output directory")
    parser.add_argument("--prefix", default="Design_Guideline", help="Slug prefix")
    parser.add_argument("--html", action="store_true", help="Render per-language HTML")
    parser.add_argument("--combined", action="store_true", help="Render combined HTML")
    parser.add_argument("--verify", action="store_true", help="Run cross-language verifier")
    args = parser.parse_args()

    cfg = json.loads(CFG_PATH.read_text(encoding="utf-8"))
    out_dir = Path(args.out).resolve()
    (out_dir / "_extract").mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    steps: list[list[str]] = []
    if args.html or args.combined:
        cmd = [sys.executable, str(SCRIPTS / "render_html.py"), "--dir", str(out_dir), "--prefix", args.prefix, "--lang", "all"]
        if args.combined:
            cmd.append("--combined")
        steps.append(cmd)
    if args.verify:
        steps.append([sys.executable, str(SCRIPTS / "verify_consistency.py"), "--dir", str(out_dir), "--prefix", args.prefix])

    for cmd in steps:
        proc = subprocess.run(cmd, capture_output=True, text=True)
        print(proc.stdout.strip())
        if proc.returncode != 0:
            print(proc.stderr.strip())
            return proc.returncode

    version = cfg["skill_version"]
    changelog = out_dir / "CHANGELOG.md"
    entry = (
        f"# Change Log — {args.prefix}\n\n"
        f"## {version} — {date.today().isoformat()}\n"
        f"- Generated with smthelp-trilingual-tech-whitepaper {version}.\n"
        f"- Languages: {', '.join(cfg['languages'])}.\n"
        f"- HTML rendered: {'yes' if args.html else 'no'}; combined: {'yes' if args.combined else 'no'}.\n"
        f"- Parity verified: {'yes' if args.verify else 'no'}.\n\n"
    )
    with changelog.open("a", encoding="utf-8") as fh:
        fh.write(entry)
    print("OK changelog updated:", changelog.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
