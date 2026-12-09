#!/usr/bin/env python3
"""Writes landing/product.json for the SM-500 / SM-506 jumper wire forming machine page.
Photos: assets/* (cleaned) copied to landing/photos/ by build_all.sh and embedded by the builder.
Own promo + Shorts are NOT in the YouTube grid: build_page_ext.py adds a "Product video" section with
<video controls> pointing at videos/<mp4>; embed_videos.py then inlines them as base64 data: URIs.
YouTube videos and catalogues = Southern Machinery's own (video board / catalogue board, read 2026-12-09).
usage: make_product.py <kit_dir>
"""
import json, os, sys
KIT = sys.argv[1]
LD = os.path.join(KIT, "landing")
gal_files = ["02-sm500-front.jpg", "03-sm500-three-views.jpg", "01-sm500-catalogue.png", "04-sm500-shaft-drive.jpg",
             "05-sm500-start-stop.jpg", "06-sm500-wire-guide.jpg", "07-jumper-dimension-diagram.png", "08-u-jumpers-sizes.jpg",
             "09-jumper-samples.jpg", "10-special-shapes.jpg", "11-offset-bend-shapes.jpg", "12-sm506-machine.png",
             "13-sm506-shapes.png", "14-shaped-wire-cases.png", "15-sm505-sleeving.png", "16-sleeved-jumpers.png",
             "20-custom-large-wire.jpg", "21-custom-touch-screen.jpg", "22-custom-heavy-duty.jpg", "23-custom-digital-compact.jpg",
             "24-custom-white-frame.jpg"]
if os.path.exists(os.path.join(KIT, "assets", "07-jumper-dimension-diagram-4x.png")):  # sharper upscale of the same SM drawing
    gal_files[6] = "07-jumper-dimension-diagram-4x.png"
for f in gal_files: assert os.path.exists(os.path.join(KIT, "assets", f)), f
gallery = [{"file": f"photos/{f}", "key": f"g{i}t"} for i, f in enumerate(gal_files, 1)]
videos = [{"id": "sBRMRw-gaHI", "t": "v1t", "d": "v1d", "dur": "1:25"},
          {"id": "KTTUTJRVT4M", "t": "v2t", "d": "v2d", "dur": "1:23"},
          {"id": "fLj6YyW7rF0", "t": "v3t", "d": "v3d", "dur": "1:46"},
          {"id": "eQ6ref1-ZSQ", "t": "v4t", "d": "v4d", "dur": "0:26"},
          {"id": "O21wG4_HmvU", "t": "v5t", "d": "v5d", "dur": "1:08"},
          {"id": "zaALa5tST0k", "t": "v6t", "d": "v6d", "dur": "1:16"}]
FA = "https://file.autoinsertion.com/public/Southern%20Machinery%20Product/"
P = {
 "file": "sm-500-sm-506-scrap-free-jumper-wire-forming-machine-tht-pcb-assembly.html",
 "canonical_base": "https://www.smthelp.com/",
 "storage_prefix": "jumperform_",
 "product_name": "Scrap-free jumper wire forming machine SM-500 / wire special-shape forming machine SM-506",
 "alternate_names": ["Jumper wire forming machine", "Jumper forming machine", "Scrap-free jumper forming machine", "U-shaped jumper machine",
                     "Wire link forming machine", "Wire special-shape forming machine", "SM-500", "SM-506", "SM-500K", "SM-505"],
 "category": "THT lead forming equipment",
 "breadcrumb_category": "THT lead cutting and forming",
 "date_published": "2026-12-09",
 "gallery": gallery, "embed_px": 760, "embed_q": 60,
 "hero": [0, 11, 7, 13, 2],
 "fit_images": [7, 10, 13],
 "how_labels": ["CUT", "AUTO", "SHAFT", "SKD11"],
 "videos": videos,
 "own_videos": [{"file": "SM-Jumper-Wire-Forming-Machine-Promo-EN.mp4", "t": "pv1t", "d": "pv1d", "vertical": False},
                {"file": "SM-Jumper-Wire-Forming-Machine-Shorts-EN.mp4", "t": "pv2t", "d": "pv2d", "vertical": True}],
 "catalogs": [
  {"t": "cat1t", "d": "cat1d", "url": FA + "SMThelp%20Electronic%20component%20Lead%20Cutting%20&%20Forming%20machine%20V1.pdf", "type": "PDF"},
  {"t": "cat2t", "d": "cat2d", "url": FA + "S-2000%20Jumper%20Wire%20Auto%20Insertion.pdf", "type": "PDF"},
  {"t": "cat3t", "d": "cat3d", "url": FA + "S-4000H%20Jumper%20Wire%20Axial%20Inserter.pdf", "type": "PDF"},
  {"t": "cat4t", "d": "cat4d", "url": FA + "Taped%20components%20lead%20cutting%20forming%20machine.pdf", "type": "PDF"},
  {"t": "cat5t", "d": "cat5d", "url": FA + "SJF1001%20Jumper%20Wire%20Feeder%20%20Southern%20Machinery%20Customized%20Feeder%20Nozzle%20Catalog%20V03.pdf", "type": "PDF"}],
 "spec_evidence": {"1": "v", "2": "c", "3": "v", "4": "v", "5": "c", "6": "c", "7": "v", "8": "v", "9": "v", "10": "v",
                   "11": "v", "12": "c", "13": "v", "14": "c", "15": "c", "16": "v"},
 "ld_spec_rows": [1, 3, 4, 7, 8, 9, 13, 16],
 "disambiguation": "SM-500 values from the Southern Machinery catalogue; lead lengths, motor power, height, weight and aluminium-core wire use are to be confirmed. SM-506 compressed-air pressure is to be confirmed. SM-500K and custom-version codes (SM-500-C-*) are to be confirmed. Output figures are catalogue values. Omron and Delixi identify electrical components only.",
 "howto_name": "How to choose and size a jumper wire forming machine",
 "howto_tools": ["Caliper", "Jumper drawing or sample", "Capacity calculator on this page"],
 "service_icons": ["📐", "🛠️", "🔩", "🏭"],
 "calc_mode": "jumpers",
 "calc_defaults": ["", "", "7200", ""],
}
json.dump(P, open(os.path.join(LD, "product.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("product.json written; own videos referenced:", [v["file"] for v in P["own_videos"]])
