#!/bin/bash
# Rebuild the kit's single-file 7-language landing page end to end.  usage: bash landing-src/build_all.sh  (from anywhere)
# Names come from kit.yaml: product.slug -> videos out/video/<slug>-{Promo,Shorts}-EN.mp4, zip out/<slug>-Landing-Page.zip
# (override the zip with outputs.landing.zip). Steps:
#   en_strings -> blogs -> [merge_tr] -> tr2json -> photos -> product.json -> build_page_ext -> check_page (pre-embed)
#   -> embed_videos (only when both final mp4s exist) -> check_page -> zip (single html file)
# Re-run after the FINAL promo/Shorts are rendered: the page embeds whatever mp4 is in out/video at build time.
set -e
K=$(cd "$(dirname "$0")/.." && pwd)
cd "$K"
REPO=$(python3 tools/kitcfg.py repo)
S="$REPO/smt-product-landing-page/scripts"
SLUG=$(python3 tools/kitcfg.py product.slug)
ZIP=$(python3 tools/kitcfg.py outputs.landing.zip); [ -n "$ZIP" ] || ZIP="$SLUG-Landing-Page.zip"
LANGS="es pt fr ar ru zh"
mkdir -p landing/i18n
python3 landing-src/en_strings.py landing/i18n/en.json
python3 landing-src/blogs.py landing/blogs.json
[ -f landing-src/tr/reuse-map.json ] && python3 landing-src/merge_tr.py $LANGS
python3 landing-src/tr2json.py $LANGS
rm -rf landing/photos; mkdir -p landing/photos
cp assets/*.jpg assets/*.jpeg assets/*.png landing/photos/ 2>/dev/null || true
python3 landing-src/make_product.py .
rm -rf out/landing; mkdir -p out/landing
python3 landing-src/build_page_ext.py landing --out out/landing
F=$(python3 -c "import json;print(json.load(open('landing/product.json'))['file'])")
echo "== check_page (before video embed)"; python3 "$S/check_page.py" landing "out/landing/$F"
if [ -f "out/video/$SLUG-Promo-EN.mp4" ] && [ -f "out/video/$SLUG-Shorts-EN.mp4" ]; then
  python3 landing-src/embed_videos.py "out/landing/$F"
  echo "== check_page (after video embed)"; python3 "$S/check_page.py" landing "out/landing/$F"
else
  echo "WARNING: out/video/$SLUG-{Promo,Shorts}-EN.mp4 missing - page still points at videos/*.mp4; rebuild after the videos are final"
fi
rm -f "out/$ZIP"
(cd out/landing && zip -q "../$ZIP" "$F")
ls -la out/landing; unzip -l "out/$ZIP"
echo "next: python3 $REPO/taobao-to-sm-marketing/scripts/scrub_check.py . --terms config/never_publish.txt ; python3 landing-src/shot.py out/landing/$F out/landing-qa en ar"
