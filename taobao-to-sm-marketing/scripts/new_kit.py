#!/usr/bin/env python3
"""Create a new product kit (taobao-to-sm-marketing v2).
usage: new_kit.py <project>/work/<product>-kit --name "Scrap-free Jumper Wire Forming Machine" --slug SM-Jumper-Wire-Forming-Machine
                  --prefix SM-5 [--category equipment] [--theme "Jason's angle"] [--platform 1688]
Creates (nothing outside the kit):
  kit.yaml (from config/config.example.yaml)   facts.md   models.py   STATUS.md   COPY-TEMPLATE.md   posters.example.json
  config/never_publish.txt (kit-local)  config/scrub_allow.txt   sm-logo.png (brand kit)
  tools/   kitcfg.py render_copy_pdf.py make_video_www.py make_posters.py (copy of scripts/make_posters.py)
  landing-src/  build_all.sh embed_videos.py build_page_ext.py make_product.py en_strings.py blogs.py tr2json.py merge_tr.py
                shot.py page_hooks.example.py tr/      (en_strings/blogs/make_product hold a worked example and refuse to
                run until rewritten: EXAMPLE_FROM guard)
  quote/make_quote.py   spec.example.json   video-promo.example.json   video-short.example.json
  sources/ extract/ img/raw/ assets/ video-src/ landing/i18n landing/photos out/{copy,video,quote,landing,posters}
"""
import os, sys, shutil, argparse, datetime, re
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
repo = os.environ.get("SMTHELP_SKILL_REPO") or os.path.dirname(root)
ap = argparse.ArgumentParser()
ap.add_argument("kit"); ap.add_argument("--name", required=True); ap.add_argument("--slug", required=True)
ap.add_argument("--prefix", default="SM-XX"); ap.add_argument("--category", default="consumable")
ap.add_argument("--theme", default=""); ap.add_argument("--platform", default="taobao")
a = ap.parse_args(); k = os.path.abspath(a.kit)
if not re.fullmatch(r"SM-[A-Za-z0-9-]+", a.slug): sys.exit("STOP: --slug must look like SM-Product-Words (letters, digits, hyphens)")
if os.path.exists(k) and os.listdir(k): sys.exit(f"STOP: {k} exists and is not empty")
today = datetime.date.today().isoformat()
shutil.copytree(os.path.join(root, "templates", "kit"), k, dirs_exist_ok=True,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
shutil.copy2(os.path.join(here, "make_posters.py"), os.path.join(k, "tools", "make_posters.py"))
logo = os.path.join(repo, "smt-brand-kit", "assets", "brand", "sm-logo.png")
if os.path.exists(logo): shutil.copy2(logo, os.path.join(k, "sm-logo.png"))
else: print("WARN: brand logo not found at", logo)
for d in ("sources", "extract", "assets", "img/raw", "video-src", "out/copy", "out/video", "out/quote", "out/landing",
          "out/posters", "landing/i18n", "landing/photos", "landing-src/tr"):
    os.makedirs(os.path.join(k, d), exist_ok=True)
y = open(os.path.join(root, "config", "config.example.yaml"), encoding="utf-8").read()
y = (y.replace('"SMT Stencil Wiping Paper Rolls"', f'"{a.name}"').replace('"SM-Stencil-Wiping-Paper"', f'"{a.slug}"')
      .replace('"SM-WP"', f'"{a.prefix}"').replace("category: consumable", f"category: {a.category}")
      .replace('theme: ""', f'theme: "{a.theme}"').replace("platform: taobao", f"platform: {a.platform}"))
open(os.path.join(k, "kit.yaml"), "w", encoding="utf-8").write(y)
def fill(p):
    p = os.path.join(k, p); s = open(p, encoding="utf-8").read()
    s = s.replace("{NAME}", a.name).replace("{SLUG}", a.slug).replace("{PREFIX}", a.prefix).replace("{DATE}", today)
    open(p, "w", encoding="utf-8").write(s)
for p in ("STATUS.md", "COPY-TEMPLATE.md", "posters.example.json"): fill(p)
open(os.path.join(k, "facts.md"), "w", encoding="utf-8").write(f"""# {a.name} - facts ({today})
INTERNAL ONLY (shop names, listing ids, CNY live here and in models.py - nowhere else).
Every fact carries a source tag; sources that disagree stay "to be confirmed" (often they are different models/versions).
Priority: SM's own catalogue / pages > primary shop (price basis) > other shops.

## Sources
| tag | file / listing | shop (internal) | card price CNY | per-SKU prices (how read) | notes |
|---|---|---|---|---|---|
| SM | SM catalogue / page | Southern Machinery | - | - | own data first |
| A | | | | | primary shop = price basis? |

## Product facts
| fact | value | source | status |
|---|---|---|---|

## Models / SKUs (original model text kept)
| tag | original model / spec text | SM code (proposed) | standard or custom version | source |
|---|---|---|---|---|

## Conflicts and open points (to be confirmed by Jason)
1.

## Not used (and why)
- supplier ISO / CE / patents / "factory direct" / delivery or warranty promises - never published
""")
open(os.path.join(k, "models.py"), "w", encoding="utf-8").write(f'''# {a.name} - SKU list ({today}). Facts and source tags: facts.md.  INTERNAL ONLY.
# Price basis: shop in kit.yaml sources.price_shop, rule sources.price_rule; cny=None until Jason names the basis.
# SM codes: Jason's scheme / SM catalogue first. A code ending "[待确认]" is a proposal (shown as "code to be confirmed").
# status: listed (priced shop SKU) | single | table (size table, confirm per order) | custom (other shops' different
#         products = made-to-order version, never priced in the quote).
# model = original listing text (internal); name_en = English description used by copy, landing and quote.
# size = outer dimensions; opening = key spec line (field name kept for the quote template).
GROUPS = {{"A": "{a.name}"}}

def R(group, code, model, name_en, size="", spec="", cny=None, status="listed", src="A", note="", brand=""):
    return dict(group=group, code=code, brand=brand, model=model, name_en=name_en, size=size, opening=spec,
                cny=cny, status=status, src=src, note=note)

ROWS = [
    # R("A", "{a.prefix}-001", "original model text", "English name", "L x W x H mm", "key spec line", cny=None, src="A"),
]

def usd(cny, markup=2.0, fx=6.6):
    """Jason's rule: USD = round(CNY x 2 / 6.6), integer dollars."""
    return None if cny is None else int(round(cny * markup / fx))

if __name__ == "__main__":
    for r in ROWS:
        print(f'{{r["group"]}}  {{r["code"]:24}} {{r["status"]:7}} cny={{r["cny"]}}  usd={{usd(r["cny"])}}  {{r["name_en"]}}')
''')
print("kit created:", k)
print("next: put the Taobao/Tmall/1688 PDFs + mp4s in sources/, add shop names to config/never_publish.txt,")
print("      fill facts.md -> models.py -> assets/ -> out/copy/<slug>-Marketing-Copy-EN.txt (SKILL.md phase 1)")
