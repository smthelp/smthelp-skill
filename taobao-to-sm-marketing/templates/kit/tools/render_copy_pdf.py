#!/usr/bin/env python3
"""Render the English copy pack out/copy/<slug>-Marketing-Copy-EN.txt to a branded A4 PDF (weasyprint).
usage: python3 tools/render_copy_pdf.py [--internal]
TXT format: line 1 = title, lines 2-3 = subtitle lines; a section is
  ======
  1. SECTION NAME
  ======
Lines with 3+ spaces between columns (or " ..") are set as monospaced tables.
Sections whose name contains "OPEN POINTS" or "INTERNAL" are left out unless --internal (publishing default).
Header images: kit.yaml outputs.copy.images (file names in assets/), else the first 4 images in assets/.
Header title: kit.yaml outputs.copy.title, else product.name_en."""
import os, re, sys, html, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kitcfg import KIT as K, get, prefix, repo_skill
from weasyprint import HTML
internal = "--internal" in sys.argv
src = os.path.join(K, "out", "copy", f"{prefix()}-Marketing-Copy-EN.txt")
if not os.path.exists(src): sys.exit(f"missing {src}")
lines = open(src, encoding="utf-8").read().splitlines()
out = []; i = 0; pre = False; skip = False
def esc(s): return html.escape(s)
while i < len(lines):
    l = lines[i]
    if l.startswith("====="):
        if i + 2 < len(lines) and lines[i + 2].startswith("====="):
            if pre: out.append("</pre>"); pre = False
            name = lines[i + 1]
            skip = (not internal) and bool(re.search(r"OPEN POINTS|INTERNAL", name, re.I))
            if not skip: out.append(f"<h2>{esc(name)}</h2>")
            i += 3; continue
        i += 1; continue
    if skip: i += 1; continue
    if i < 3:
        out.append(f"<h1>{esc(l)}</h1>" if i == 0 else f"<p class=sub>{esc(l)}</p>"); i += 1; continue
    tabular = bool(re.search(r"\S {3,}\S", l)) or " .." in l
    if tabular and not pre: out.append("<pre>"); pre = True
    if not tabular and pre: out.append("</pre>"); pre = False
    if pre: out.append(esc(l))
    elif l.strip() == "": out.append("<br>")
    else: out.append(f"<p>{esc(l)}</p>")
    i += 1
if pre: out.append("</pre>")
names = get("outputs.copy.images") or sorted(os.path.basename(p) for p in glob.glob(os.path.join(K, "assets", "*")) if p.lower().endswith((".jpg", ".jpeg", ".png")))[:4]
imgs = "".join(f'<img src="file://{K}/assets/{n}">' for n in names)
logo = os.path.join(K, "sm-logo.png")
if not os.path.exists(logo): logo = os.path.join(repo_skill("smt-brand-kit"), "assets", "brand", "sm-logo.png")
title = get("outputs.copy.title") or get("product.name_en", "")
# keep the footer short: a long @bottom-center string wraps onto two lines in narrow renderers
doc = f"""<html><head><style>
@page{{size:A4;margin:14mm 14mm 16mm;@bottom-center{{content:"Southern Machinery | www.smthelp.com | info@smthelp.com | WhatsApp +86 136 0256 2576 - " counter(page);font:7.5pt DejaVu Sans;color:#0AA5A5}}}}
body{{font-family:'DejaVu Sans';font-size:9pt;color:#222;line-height:1.35}}
.top{{display:flex;justify-content:space-between;align-items:center;border-bottom:4px solid #90C641;padding-bottom:6px;margin-bottom:6px}}
h1{{color:#003141;font-size:15pt;margin:4px 0}} .sub{{color:#666;font-size:8pt;margin:0}}
h2{{background:#90C641;color:#fff;font-size:10.5pt;padding:4px 8px;margin:12px 0 4px;page-break-after:avoid}}
p{{margin:1px 0}} pre{{font-family:'DejaVu Sans Mono';font-size:6.9pt;background:#f4f9ec;padding:6px;white-space:pre;overflow:hidden}}
.imgs img{{height:105px;margin-right:6px;border:1px solid #ddd}}
</style></head><body><div class=top><img src="file://{logo}" style="height:42px"><b style="color:#003141">{esc(title)}</b></div>
<div class=imgs>{imgs}</div>{chr(10).join(out)}</body></html>"""
dst = src[:-4] + ".pdf"; HTML(string=doc).write_pdf(dst); print(dst)
