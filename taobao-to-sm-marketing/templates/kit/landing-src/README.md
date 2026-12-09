# landing-src - single-file 7-language landing page (taobao-to-sm-marketing v2)
Rebuild: `bash landing-src/build_all.sh` (from anywhere). Names come from kit.yaml (product.slug).
Base builder: smthelp-skill/smt-product-landing-page/scripts/build_page.py + check_page.py (unchanged).

| file | edit per product? | what it does |
|---|---|---|
| en_strings.py | YES (worked example inside, EXAMPLE_FROM guard) | English master strings -> landing/i18n/en.json |
| blogs.py | YES (guard) | 8 English articles x 6 paragraphs -> landing/blogs.json |
| make_product.py | YES, CONFIG block (guard) | landing/product.json: photos, SM YouTube + catalogues, sections, nav, show_open_points |
| tr/<lang>.txt | YES | key\|value translations for es pt fr ar ru zh (ar + ru: ask for native review) |
| neutral_keys.txt | optional | keys copied from en (codes, numbers) when missing in tr files |
| page_hooks.py | optional | product-only sections / calculator (copy page_hooks.example.py) |
| build_page_ext.py | no | generic sections: product blocks, FAB, compare, selection (codes from models.py, no prices), custom, apps, own videos; removes "Open points" unless show_open_points |
| embed_videos.py | no | inlines out/video/<slug>-{Promo,Shorts}-EN.mp4 (720/480 px, CRF 28) + poster frames as data: URIs |
| tr2json.py / merge_tr.py | no | translations -> i18n json with key-parity check / reuse identical strings from an older kit |
| shot.py | no | desktop + mobile screenshots per language; reports broken images, rtl, horizontal scroll, JS errors |

Order: build after the FINAL promo + Shorts exist (or rebuild after re-rendering them) - the page embeds what is in out/video.
Then: scrub_check.py (default and --visible-text), shot.py en ar, look at the PNGs.
