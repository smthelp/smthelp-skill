#!/usr/bin/env python3
"""Writes landing/product.json (page config) for this kit. TEMPLATE = worked example from the SM-500 / SM-506 jumper kit.
Edit the CONFIG block for the new product; everything else is generic.
* Photos: cleaned assets/* (build_all.sh copies them to landing/photos/; the builder embeds them as base64).
  Gallery captions are en keys g1t, g2t ... in the order of PHOTOS.
* Own promo + Shorts: out/video/<slug>-{Promo,Shorts}-EN.mp4 (slug from kit.yaml) -> #pvideo section;
  embed_videos.py inlines them as data: URIs after the build (single-file page).
* YouTube videos + catalogues: Southern Machinery's own only (video board / catalogue board on file.autoinsertion.com).
* selection / custom rows: SM codes must exist in models.py; "[待确认]" codes are shown as "code to be confirmed".
  Cells starting with "@" are en keys (translated); other cells are language-neutral values (numbers, sizes).
  NEVER put prices here.
* show_open_points: false (default) removes the "Open points" section for publishing; true = internal review build.
usage: make_product.py <kit_dir>
"""
import json, os, sys
KIT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, os.path.join(KIT, "tools"))
from kitcfg import prefix
EXAMPLE_FROM = "jumper-forming-machine kit (SM-500 / SM-506), 2026-12-09"  # set to "" once CONFIG is rewritten for THIS product
if EXAMPLE_FROM and not os.environ.get("SM_ALLOW_EXAMPLE"):
    sys.exit(f"STOP: make_product.py still holds the example config from the {EXAMPLE_FROM}; edit CONFIG, then set EXAMPLE_FROM = \"\".")
LD = os.path.join(KIT, "landing"); SLUG = prefix()

# ------------------------------ CONFIG (per product) ------------------------------
PHOTOS = ["02-sm500-front.jpg", "03-sm500-three-views.jpg", "01-sm500-catalogue.png", "04-sm500-shaft-drive.jpg",
          "05-sm500-start-stop.jpg", "06-sm500-wire-guide.jpg", "07-jumper-dimension-diagram.png", "08-u-jumpers-sizes.jpg",
          "09-jumper-samples.jpg", "10-special-shapes.jpg", "11-offset-bend-shapes.jpg", "12-sm506-machine.png",
          "13-sm506-shapes.png", "14-shaped-wire-cases.png", "15-sm505-sleeving.png", "16-sleeved-jumpers.png",
          "20-custom-large-wire.jpg", "21-custom-touch-screen.jpg", "22-custom-heavy-duty.jpg", "23-custom-digital-compact.jpg",
          "24-custom-white-frame.jpg"]
UPSCALED = {"07-jumper-dimension-diagram.png": "07-jumper-dimension-diagram-4x.png"}  # use the sharper upscale when present
YOUTUBE = [("sBRMRw-gaHI", "1:25"), ("KTTUTJRVT4M", "1:23"), ("fLj6YyW7rF0", "1:46"), ("eQ6ref1-ZSQ", "0:26"),
           ("O21wG4_HmvU", "1:08"), ("zaALa5tST0k", "1:16")]                      # SM channel only; keys v1t/v1d ...
FA = "https://file.autoinsertion.com/public/Southern%20Machinery%20Product/"
CATALOGS = [FA + "SMThelp%20Electronic%20component%20Lead%20Cutting%20&%20Forming%20machine%20V1.pdf",
            FA + "S-2000%20Jumper%20Wire%20Auto%20Insertion.pdf",
            FA + "S-4000H%20Jumper%20Wire%20Axial%20Inserter.pdf",
            FA + "Taped%20components%20lead%20cutting%20forming%20machine.pdf",
            FA + "SJF1001%20Jumper%20Wire%20Feeder%20%20Southern%20Machinery%20Customized%20Feeder%20Nozzle%20Catalog%20V03.pdf"]  # keys cat1t/cat1d ...
P = {
 "file": "sm-500-sm-506-scrap-free-jumper-wire-forming-machine-tht-pcb-assembly.html",   # SEO file name of the page
 "canonical_base": "https://www.smthelp.com/",
 "storage_prefix": "jumperform_",
 "product_name": "Scrap-free jumper wire forming machine SM-500 / wire special-shape forming machine SM-506",
 "alternate_names": ["Jumper wire forming machine", "Jumper forming machine", "Scrap-free jumper forming machine", "U-shaped jumper machine",
                     "Wire link forming machine", "Wire special-shape forming machine", "SM-500", "SM-506", "SM-505"],
 "category": "THT lead forming equipment",
 "breadcrumb_category": "THT lead cutting and forming",
 "date_published": "2026-12-09",
 "embed_px": 760, "embed_q": 60,
 "hero": [0, 11, 7, 13, 2], "fit_images": [7, 10, 13],          # indexes into PHOTOS
 "how_labels": ["CUT", "AUTO", "SHAFT", "SKD11"],
 "spec_evidence": {"1": "v", "2": "c", "3": "v", "4": "v", "5": "c", "6": "c", "7": "v", "8": "v", "9": "v", "10": "v",
                   "11": "v", "12": "c", "13": "v", "14": "c", "15": "c", "16": "v"},   # v = verified, c = to be confirmed
 "ld_spec_rows": [1, 3, 4, 7, 8, 9, 13, 16],
 "disambiguation": "SM-500 values from the Southern Machinery catalogue; lead lengths, motor power, height, weight and aluminium-core wire use are to be confirmed. Codes marked to be confirmed are proposals. Output figures are catalogue values. Omron and Delixi identify electrical components only.",
 "howto_name": "How to choose and size a jumper wire forming machine",
 "howto_tools": ["Caliper", "Jumper drawing or sample", "Capacity calculator on this page"],
 "service_icons": ["📐", "🛠️", "🔩", "🏭"],
 "calc_mode": "jumpers", "calc_defaults": ["", "", "7200", ""],   # custom calculators live in landing-src/page_hooks.py
 # ---- build_page_ext.py sections ----
 "product_sections": [
   {"id": "sm500", "prefix": "p5", "main": 0, "thumbs": [1, 3, 4, 5],
    "kd": [["p5_k1", "0.5-0.8 mm"], ["p5_k2", "5-30 mm"], ["p5_k3", "@p5_v3"], ["p5_k4", "@p5_v4"]]},
   {"id": "sm506", "prefix": "p6", "main": 11, "thumbs": [12, 13, 9],
    "kd": [["p6_k1", "0.5-1.2 mm"], ["p6_k2", "@p6_v2"], ["p6_k3", "120 W"], ["p6_k4", "220 VAC 50 Hz"],
           ["p6_k5", "L560 × W420 × H490 mm"], ["p6_k6", "85 kg"]]}],
 "compare": {"cols": ["SM-500", "SM-506"]},
 "selection": {"headers": ["bh_c", "bh_n", "bh_w", "bh_o", "bh_s", "bh_st"],
               "rows": [["SM-500", "@n1", "0.5-0.8 mm", "≤ 7,200 pcs/h", "320 × 300 × 490", "@st_std"],
                        ["SM-500K", "@n2", "0.5-0.8 mm", "@on_req", "@on_req", "@st_draw"],
                        ["SM-506", "@n3", "0.5-1.2 mm", "3,600 pcs/h", "560 × 420 × 490", "@st_std"],
                        ["SM-505", "@n4", "0.6-0.8 mm", "2,400 pcs/h", "@on_req", "@st_cus"],
                        ["SM-500-C-LW", "@n5", "0.8-1.6 mm", "3,600-4,000 pcs/h", "500 × 550 × 600", "@st_cus"],
                        ["SM-500-C-DS", "@n6", "0.5-1.0 mm", "7,200 pcs/h", "320 × 300 × 490", "@st_cus"],
                        ["SM-500-C-HD", "@n7", "1.5-2.0 mm", "300-4,500 pcs/h", "960 × 750 × 1200", "@st_cus"],
                        ["SM-500-C-MINI", "@n8", "0.5-0.6 / 0.8-1.0 mm", "8,500 pcs/h", "@on_req", "@st_cus"],
                        ["SM-500-C-QC", "@n9", "@on_req", "7,500 pcs/h", "330 × 400 × 520", "@st_cus"],
                        ["SM-500-C-ST", "@n10", "0.5-0.8 mm", "4,500-7,200 pcs/h", "320 × 300 × 520", "@st_cus"]]},
 "custom": {"rows": [["SM-505", "cu1"], ["SM-500-C-LW", "cu2"], ["SM-500-C-DS", "cu3"], ["SM-500-C-HD", "cu4"],
                     ["SM-500-C-MINI", "cu5"], ["SM-500-C-QC", "cu6"], ["SM-500-C-ST", "cu7"]], "strip": [14, 16, 17, 18, 19]},
 "show_open_points": False,
 "nav": [["#why", "nav_why"], ["#sm500", "nav_sm500"], ["#sm506", "nav_sm506"], ["#models", "nav_models"], ["#spec", "nav_spec"],
         ["#roi", "nav_calc"], ["#pvideo", "nav_videos"], ["#blog", "nav_blog"], ["#faq", "nav_faq"]],
}
# ------------------------------ generic part ------------------------------
for k, v in UPSCALED.items():
    if os.path.exists(os.path.join(KIT, "assets", v)): PHOTOS[PHOTOS.index(k)] = v
for f in PHOTOS: assert os.path.exists(os.path.join(KIT, "assets", f)), f"missing assets/{f}"
P["gallery"] = [{"file": f"photos/{f}", "key": f"g{i}t"} for i, f in enumerate(PHOTOS, 1)]
P["videos"] = [{"id": y, "t": f"v{i}t", "d": f"v{i}d", "dur": d} for i, (y, d) in enumerate(YOUTUBE, 1)]
P["catalogs"] = [{"t": f"cat{i}t", "d": f"cat{i}d", "url": u, "type": "PDF"} for i, u in enumerate(CATALOGS, 1)]
P["own_videos"] = [{"file": f"{SLUG}-Promo-EN.mp4", "t": "pv1t", "d": "pv1d", "vertical": False},
                   {"file": f"{SLUG}-Shorts-EN.mp4", "t": "pv2t", "d": "pv2d", "vertical": True}]
os.makedirs(LD, exist_ok=True)
json.dump(P, open(os.path.join(LD, "product.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("product.json written:", len(PHOTOS), "photos; own videos:", [v["file"] for v in P["own_videos"]])
