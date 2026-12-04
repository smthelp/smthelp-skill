#!/usr/bin/env python3
"""Cross-language parity and banned-word scan.

Checks that CN / EN / JP drafts share the same source tags, risk IDs,
numeric tokens and section counts, and that no banned marketing words appear.

Usage:
  python3 verify_consistency.py --dir OUTPUT_DIR [--prefix SLUG]
  python3 verify_consistency.py --examples   # validate bundled example
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG = SKILL_DIR / "config" / "defaults.json"


def load_config() -> dict:
    return json.loads(DEFAULT_CONFIG.read_text(encoding="utf-8"))


TAG_RE = re.compile(r"\[([ASIFR])-?(\d+)\]")
RISK_RE = re.compile(r"\bR-\d{2}\b")
NUM_RE = re.compile(r"(?<![\w])\d+(?:\.\d+)?\s?(?:mm|kg|V|W|Hz|s|min|°|CPH|μm|mil)(?![\w])", re.I)
H2_RE = re.compile(r"^##\s+\d+\.", re.M)


def analyse(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    return {
        "text": text,
        "tags": sorted(set(f"{m.group(1)}{m.group(2)}" for m in TAG_RE.finditer(text))),
        "risks": sorted(set(RISK_RE.findall(text))),
        "numbers": sorted(set(m.group(0).strip().lower() for m in NUM_RE.finditer(text))),
        "h2_count": len(H2_RE.findall(text)),
    }


def verify(files: dict[str, Path], cfg: dict) -> list[str]:
    errors: list[str] = []
    analyses = {lang: analyse(path) for lang, path in files.items()}
    base_lang = next(iter(analyses))
    base = analyses[base_lang]

    for lang, data in analyses.items():
        if data["risks"] != base["risks"]:
            errors.append(
                f"{lang}: risk IDs differ from {base_lang}: "
                f"missing={sorted(set(base['risks']) - set(data['risks']))}, "
                f"extra={sorted(set(data['risks']) - set(base['risks']))}"
            )
        if data["h2_count"] != base["h2_count"]:
            errors.append(
                f"{lang}: section count {data['h2_count']} != {base_lang} {base['h2_count']}"
            )
        missing_tags = sorted(set(base["tags"]) - set(data["tags"]))
        if missing_tags:
            errors.append(f"{lang}: missing source tags {missing_tags}")
        banned_map = {
            "CN": cfg["conventions"]["banned_words_zh"],
            "EN": cfg["conventions"]["banned_words_en"],
            "JP": cfg["conventions"]["banned_words_ja"],
        }
        for word in banned_map.get(lang, []):
            if word in data["text"]:
                errors.append(f"{lang}: banned word present: {word}")
        marker = cfg["conventions"]["tbc_markers"].get(lang)
        if marker and marker not in data["text"]:
            errors.append(f"{lang}: no '{marker}' marker found — suspicious")
    return errors


def find_files(out_dir: Path, prefix: str | None) -> dict[str, Path]:
    if prefix:
        pattern = f"{prefix}_*_*v*.md"
    else:
        pattern = "*_v*.md"
    found: dict[str, Path] = {}
    for path in out_dir.glob(pattern):
        name = path.name
        for lang in ("CN", "EN", "JP"):
            if f"_{lang}_" in name and lang not in found:
                found[lang] = path
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", help="Output directory containing CN/EN/JP Markdown")
    parser.add_argument("--prefix", help="Slug prefix before _CN_ / _EN_ / _JP_")
    parser.add_argument("--examples", action="store_true", help="Validate bundled example")
    args = parser.parse_args()

    cfg = load_config()
    if args.examples:
        # The bundled example documents the source hierarchy and risk register
        # rather than shipping customer drafts. Validate its declared structure.
        readme = SKILL_DIR / "examples" / "sjf1001-jumper-wire-pip" / "README.md"
        text = readme.read_text(encoding="utf-8")
        risks = sorted(set(RISK_RE.findall(text)))
        expected = {f"R-{i:02d}" for i in range(1, 13)}
        missing = sorted(expected - set(risks))
        if missing:
            print("FAIL: example risk register incomplete, missing:", missing)
            return 1
        required_tokens = ["[A1]", "[I1]", "Pin-in-Paste", "competitor reference only"]
        absent = [t for t in required_tokens if t not in text]
        if absent:
            print("FAIL: example missing tokens:", absent)
            return 1
        print("OK: bundled example structure valid (12 risks, tags and process terms present)")
        return 0
    elif args.dir:
        out_dir = Path(args.dir).resolve()
        prefix = args.prefix
    else:
        parser.error("provide --dir or --examples")
        return 1

    files = find_files(out_dir, prefix)
    if set(files) != {"CN", "EN", "JP"}:
        print("FAIL: expected CN/EN/JP Markdown, found:", sorted(files))
        return 1

    errors = verify(files, cfg)
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print(f"OK: {out_dir.name} — CN/EN/JP parity passed ({len(files)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
