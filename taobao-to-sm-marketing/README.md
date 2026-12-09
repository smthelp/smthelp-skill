# taobao-to-sm-marketing (v2.0.0)
Taobao / Tmall / 1688 product pages (PDF or link) + a theme -> Southern Machinery branded marketing kit:
facts + SKU table, copy TXT + PDF, 17-slide PPT (+PDF), single-file 7-language landing page with embedded promo + Shorts,
promo / Shorts videos + SRT + YouTube SEO, posters (social / story / A4 print), and a separate USD quote (the only place with prices).
Full rules: SKILL.md (Chinese). History: CHANGELOG.md.

Quick start
```bash
R=/workspace/repos/smthelp-skill/taobao-to-sm-marketing
python3 $R/scripts/new_kit.py work/<product>-kit --name "<English name>" --slug SM-<Seo-Words> --prefix SM-XX --theme "<angle>"
bash $R/scripts/patch_pptr.sh                       # PPT validator that honours meta.allow_brands
# Phase 1: sources/ -> facts.md -> models.py -> assets/ -> out/copy/<slug>-Marketing-Copy-EN.txt
python3 work/<product>-kit/tools/render_copy_pdf.py
python3 work/<product>-kit/quote/make_quote.py --skip-unpriced      # only with a price basis from Jason
# Phase 2 (parallel): PPT run.py, tools/make_video_www.py, tools/make_posters.py, then landing-src/build_all.sh
python3 $R/scripts/scrub_check.py work/<product>-kit && python3 $R/scripts/scrub_check.py work/<product>-kit --visible-text
```
Requires: python3 with pillow, pyyaml, weasyprint, openpyxl, edge-tts, playwright (screenshots); ffmpeg/ffprobe; poppler-utils; node (check_page).
Sibling skills used from the same repo: smt-brand-kit, smt-product-ppt-rebrand, smt-product-landing-page.
