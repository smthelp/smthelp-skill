#!/usr/bin/env python3
"""Writes landing/product.json for the SMT PCB Magazine Rack (ESD) page.
Photos: assets/*.jpg (cleaned) copied to landing/photos/ by build_all.sh and embedded by the builder.
Own promo + Shorts are NOT in the YouTube grid: build_page_ext.py adds a "Product video" section with
<video controls> pointing at videos/<mp4>; embed_videos.py then inlines them as base64 data: URIs.
YouTube videos and catalogues = Southern Machinery's own (video board / catalogue board, 2026-11-21).
usage: make_product.py <kit_dir>
"""
import json, os, sys
KIT = sys.argv[1]
LD = os.path.join(KIT, "landing")
gal_files = ["03-rack-355x320x563-studio.jpg", "01-rack-355x320x563-standard-photo.jpg", "11-rack-loaded-with-pcbs.jpg",
             "12-gear-track-width-adjust-detail.jpg", "07-rack-on-magazine-loader.jpg", "04-rack-20-slot-355x320x263-dims.jpg",
             "05-rack-30-slot-355x320x363-dims.jpg", "06-rack-460x400x563-dims.jpg", "13-rack-dims-355x320x563.jpg",
             "08-rack-front-view.jpg", "09-rack-top-base-view.jpg", "10-rack-narrow-width-setting.jpg",
             "02-rack-open-frame-base-view.jpg", "20-custom-aluminium-side-plates.jpg", "21-custom-aluminium-side-plates-top.jpg",
             "22-custom-all-aluminium-rack.jpg", "23-custom-aluminium-slot-pcb-closeup.jpg", "24-custom-black-rack.jpg"]
gallery = [{"file": f"photos/{f}", "key": f"g{i}t"} for i, f in enumerate(gal_files, 1)]
videos = [{"id": "3NqHcrmLeKM", "t": "v1t", "d": "v1d", "dur": "1:00"},
          {"id": "U-1s2IeWTA8", "t": "v2t", "d": "v2d", "dur": "2:51"},
          {"id": "X8wPNBEsO8Q", "t": "v3t", "d": "v3d", "dur": "0:11"},
          {"id": "8YnDoTNyUMs", "t": "v4t", "d": "v4d", "dur": "0:21"},
          {"id": "WlzREdGiQys", "t": "v5t", "d": "v5d", "dur": "1:35"},
          {"id": "a_yVQjYmT9U", "t": "v6t", "d": "v6d", "dur": "3:22"}]
FA = "https://file.autoinsertion.com/public/"
P = {
 "file": "s6601-smt-pcb-esd-magazine-rack-50-slot-loader-unloader-smart-ems-pcb-assembly.html",
 "canonical_base": "https://www.smthelp.com/",
 "storage_prefix": "magrack_",
 "product_name": "SMT PCB ESD Magazine Rack (S6601 / SE6601 series)",
 "alternate_names": ["ESD magazine rack", "PCB magazine rack", "PCB loader magazine", "Anti-static PCB magazine", "S6601", "SE6601", "S6607", "S6608"],
 "category": "SMT board handling",
 "breadcrumb_category": "SMT board handling",
 "date_published": "2026-11-21",
 "gallery": gallery, "embed_px": 720, "embed_q": 55,
 "hero": [0, 2, 3, 4, 1],
 "fit_images": [0, 7, 5],
 "how_labels": ["ESD", "10 mm", "GEAR", "STEEL"],
 "videos": videos,
 "own_videos": [{"file": "SM-SMT-PCB-Magazine-Rack-Promo-EN.mp4", "t": "pv1t", "d": "pv1d", "vertical": False},
                {"file": "SM-SMT-PCB-Magazine-Rack-Shorts-EN.mp4", "t": "pv2t", "d": "pv2d", "vertical": True}],
 "catalogs": [
  {"t": "cat1t", "d": "cat1d", "url": FA + "Southern%20Machinery%20Product/SMT%20PCB%20ESD%20Magazine%20Rack%20Catalog.pdf", "type": "PDF"},
  {"t": "cat2t", "d": "cat2d", "url": FA + "Southern%20Machinery%20Product/SMT,ESD%20Magazine%20Rack.pdf", "type": "PDF"},
  {"t": "cat3t", "d": "cat3d", "url": FA + "Southern%20Machinery%20Product/smt%20pcb%20magazine%20rack%20slots%20stopper.pdf", "type": "PDF"},
  {"t": "cat4t", "d": "cat4d", "url": FA + "Southern%20Machinery%20Product/Magazine%20rack%20clamp.pdf", "type": "PDF"},
  {"t": "cat5t", "d": "cat5d", "url": FA + "Southern%20Machinery%20Product/PCB%20Loader%20Unloader-SMThelp.pdf", "type": "PDF"}],
 "spec_evidence": {"1": "v", "2": "v", "3": "v", "4": "v", "5": "v", "6": "c", "7": "v", "8": "v", "9": "v",
                   "10": "c", "11": "v", "12": "c", "13": "c", "14": "v"},
 "ld_spec_rows": [1, 3, 4, 5, 7, 8, 9, 11],
 "disambiguation": "Given on request with the quotation: surface resistance of the slot plates, slot width and depth, load rating, temperature rating of the aluminium versions, flame rating and net weight. Codes S6602-P, S6603-P, S6604-P, S6601-25W, S6601-AL and S6601-ALS and the custom-version codes are to be confirmed. Loader or unloader brands named in a quotation identify compatibility only.",
 "howto_name": "How to choose and size an ESD PCB magazine rack",
 "howto_tools": ["Ruler or caliper", "Loader or unloader manual", "Rack planner on this page"],
 "service_icons": ["📐", "🛠️", "📦", "🏭"],
 "calc_mode": "racks",
 "calc_defaults": ["", "50", "", ""],
}
json.dump(P, open(os.path.join(LD, "product.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("product.json written; own videos referenced:", [v["file"] for v in P["own_videos"]])
