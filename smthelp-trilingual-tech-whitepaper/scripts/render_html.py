#!/usr/bin/env python3
"""Render Markdown drafts into branded, A4 print-ready HTML.

Usage:
  python3 render_html.py --dir OUTPUT_DIR [--prefix SLUG] [--lang CN|EN|JP|all] [--combined]

Requires: markdown (pip install markdown). If unavailable, prints an instruction and exits 1.
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

try:
    import markdown
except ImportError:
    print("FAIL: Python 'markdown' package required (pip install markdown)")
    sys.exit(1)

SKILL_DIR = Path(__file__).resolve().parent.parent
CSS_PATH = SKILL_DIR / "templates" / "html-print.css"
CFG_PATH = SKILL_DIR / "config" / "defaults.json"
LANG_PATH = SKILL_DIR / "config" / "languages.json"

COVER_ZH = """<section class="cover">
<header class="masthead"><div class="brandline"><span class="brandmark"></span>SOUTHERN MACHINERY · SMART EMS FACTORY PARTNER</div>
<div class="kicker">三语合订版 · 中文 / English / 日本語 · Version {version} · {date}</div>
<h1>{title}</h1><div class="rule"></div></header>
<blockquote><p>本合订版包含同一技术指引的中文、英文、日文三个版本。所有数值均标注来源；未覆盖项标注「待确认」。</p>
<p>This edition contains the Chinese, English and Japanese versions of the same guideline. Every figure is tagged; unsupported items are marked “to be confirmed”.</p>
<p>本合訂版には同一ガイドラインの中国語・英語・日本語版が含まれます。全数値に出典を付与し、未記載項目は「未確定」と明記しています。</p></blockquote>
</section>"""

COVER_EN = COVER_ZH.replace(
    "三语合订版 · 中文 / English / 日本語",
    "Trilingual Edition · 中文 / English / 日本語",
)


def load_cfg() -> dict:
    cfg = json.loads(CFG_PATH.read_text(encoding="utf-8"))
    lang_cfg = json.loads(LANG_PATH.read_text(encoding="utf-8"))
    cfg["languages"] = lang_cfg["languages"]
    cfg["language_order"] = lang_cfg.get("language_order", ["CN", "EN", "JP"])
    return cfg


def find_md(out_dir: Path, prefix: str | None) -> dict[str, Path]:
    found: dict[str, Path] = {}
    for path in sorted(out_dir.glob("*_v*.md")):
        if any(f"_{lang}_" in path.name for lang in ("CN", "EN", "JP")):
            lang = next(l for l in ("CN", "EN", "JP") if f"_{l}_" in path.name)
            if prefix and not path.name.startswith(prefix):
                continue
            found.setdefault(lang, path)
    return found


def title_from_md(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def strip_first_h1(text: str) -> tuple[str, str]:
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("# "):
            return line[2:].strip(), "\n".join(lines[:i] + lines[i + 1 :])
    return "", text


def convert(md_text: str) -> str:
    return markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists", "attr_list"],
        output_format="html5",
    )


def doc(lang: str, title: str, body: str, css: str, cfg: dict) -> str:
    langs = cfg["languages"]
    html_lang = {
        "CN": langs["CN"]["html_lang"],
        "EN": langs["EN"]["html_lang"],
        "JP": langs["JP"]["html_lang"],
    }[lang]
    kicker = langs[lang]["kicker"]
    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title><style>{css}</style></head>
<body><div class="sheet">
<header class="masthead"><div class="brandline"><span class="brandmark"></span>SOUTHERN MACHINERY · SMART EMS FACTORY PARTNER</div>
<div class="kicker">{html.escape(kicker)} · www.smthelp.com</div><h1>{html.escape(title)}</h1><div class="rule"></div></header>
<main class="content">{body}</main>
<footer class="footerbar"><div>© 2011–2026 Southern Machinery. All rights reserved.</div>
<div class="cta">For engineering review · info@smthelp.com</div></footer>
</div></body></html>
"""


def combined(files: dict[str, Path], css: str, cfg: dict) -> str:
    order = ["CN", "EN", "JP"]
    cover = COVER_EN.format(title="SJF1001 PIP Design Guideline — Trilingual Edition", version="1.0.0", date="2026-12-04")
    parts = [cover]
    for lang in order:
        if lang not in files:
            continue
        title, body = strip_first_h1(files[lang].read_text(encoding="utf-8"))
        label = cfg["languages"][lang]["label"]
        parts.append(
            f'<section class="chapter" lang="{cfg["languages"][lang]["html_lang"]}">'
            f'<div class="chapter-banner"><span class="pill">{html.escape(label)}</span>CHAPTER · {lang}</div>'
            f'<h1 class="doc-title">{html.escape(title)}</h1>'
            f'<div class="content">{convert(body)}</div></section>'
        )
    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Trilingual Technical Guideline</title><style>{css}</style></head><body><div class="sheet">
{''.join(parts)}
<footer class="footerbar"><div>© 2011–2026 Southern Machinery. All rights reserved.</div>
<div class="cta">For engineering review · info@smthelp.com</div></footer></div></body></html>
"""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", required=True)
    parser.add_argument("--prefix", default=None)
    parser.add_argument("--lang", default="all", choices=["CN", "EN", "JP", "all"])
    parser.add_argument("--combined", action="store_true")
    args = parser.parse_args()

    cfg = load_cfg()
    css = CSS_PATH.read_text(encoding="utf-8")
    out_dir = Path(args.dir).resolve()
    files = find_md(out_dir, args.prefix)
    if not files:
        print("FAIL: no CN/EN/JP Markdown found")
        return 1

    langs = list(files) if args.lang == "all" else [args.lang]
    for lang in langs:
        if lang not in files:
            print(f"FAIL: {lang} draft missing")
            return 1
        src = files[lang]
        title, body = strip_first_h1(src.read_text(encoding="utf-8"))
        dest = src.with_suffix(".html")
        dest.write_text(doc(lang, title or src.stem, convert(body), css, cfg), encoding="utf-8")
        print("OK", dest.name, dest.stat().st_size, "bytes")

    if args.combined:
        stem = next(iter(files.values())).name
        slug = stem.split("_CN_")[0] if "_CN_" in stem else "Guideline"
        dest = out_dir / f"{slug}_Trilingual_v1.0.html"
        dest.write_text(combined(files, css, cfg), encoding="utf-8")
        print("OK", dest.name, dest.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
