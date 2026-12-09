#!/usr/bin/env python3
"""Writes landing/product.json for the AI Radial Splicing Tape page.
Photos: assets/*.jpg|png (cleaned; SM's own photos carry the Southern Machinery mark) copied to landing/photos/ by build_all.sh.
Self-hosted promo/Shorts videos are added only if they exist in out/video/; otherwise only
Southern Machinery YouTube videos are used.
usage: make_product.py <kit_dir>
"""
import json, os, sys, subprocess
KIT = sys.argv[1]
LD = os.path.join(KIT, "landing")
gal_files = ["01-hero-sm.png", "13-splice-on-tape.jpg", "14-splice-steps.jpg", "10-6hole-roll.jpg", "11-5hole-roll.jpg",
             "12-multi-hole-roll.jpg", "02-sm-detail.jpg", "03-sm-rolls.jpg", "15-strip-hand.jpg", "17-sheets.jpg",
             "19-black.jpg", "18-pack.jpg", "04-sm-production.png"]
gallery = [{"file": f"photos/{f}", "key": f"g{i}t"} for i, f in enumerate(gal_files, 1)]
videos = []
own = [("SM-AI-Radial-Splicing-Tape-Promo-EN.mp4", "promo-poster.jpg", "v7t", "v7d"),
       ("SM-AI-Radial-Splicing-Tape-Shorts-EN.mp4", "shorts-poster.jpg", "v8t", "v8d")]
found = []
# Own promo/Shorts are opt-in (SM_LP_OWN_VIDEOS=1): on 2026-11-20 they were still being produced by the video step.
# Before enabling, add v7t/v7d/v8t/v8d to en_strings.py and every tr/<lang>.txt.
for mp4, poster, tk, dk in own:
    p = os.path.join(KIT, "out", "video", mp4)
    if os.environ.get("SM_LP_OWN_VIDEOS") == "1" and os.path.exists(p):
        os.makedirs(os.path.join(LD, "videos"), exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-vf", "scale=540:-2", "-c:v", "libx264", "-crf", "30", "-preset", "medium",
                        "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", os.path.join(LD, "videos", mp4)], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "3", "-i", p, "-frames:v", "1", "-vf", "scale=480:-2", os.path.join(LD, "videos", poster)], check=True)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())
        found.append({"src": f"videos/{mp4}", "poster": f"videos/{poster}", "t": tk, "d": dk, "dur": f"{int(dur)//60}:{int(dur)%60:02d}"})
videos += found
# Southern Machinery YouTube channel videos (ids from the SM video board)
videos += [{"id": "geoCEzNc0q4", "t": "v1t", "d": "v1d", "dur": "0:57"},
           {"id": "GcRmX0t57qA", "t": "v2t", "d": "v2d", "dur": "6:07"},
           {"id": "G6uNv0OXYmk", "t": "v3t", "d": "v3d", "dur": "0:52"},
           {"id": "WP61N6pmDJU", "t": "v4t", "d": "v4d", "dur": "1:19"},
           {"id": "j8uu7TQkWMY", "t": "v5t", "d": "v5d", "dur": "0:11"},
           {"id": "Q27fcxMPOgI", "t": "v6t", "d": "v6d", "dur": "1:11"}]
FA = "https://file.autoinsertion.com/public/"
P = {
 "file": "sct-ai-radial-splicing-tape-3-5-6-hole-masking-kraft-paper-smart-ems-pcb-assembly.html",
 "canonical_base": "https://www.smthelp.com/",
 "storage_prefix": "aisplicetape_",
 "product_name": "AI Radial Splicing Tape (SCT series)",
 "alternate_names": ["AI splicing tape", "Auto insertion splice tape", "Radial splice tape", "SCT-031000", "SCT-030500", "SCT-051000", "SCT-050500"],
 "category": "THT auto insertion consumables",
 "breadcrumb_category": "THT insertion consumables",
 "date_published": "2026-11-20",
 "gallery": gallery, "embed_px": 720, "embed_q": 55,
 "hero": [0, 1, 2, 3, 5],
 "fit_images": [0, 3, 10],
 "how_labels": ["HOLES", "MASKING", "KRAFT", "LINER"],
 "videos": videos,
 "catalogs": [
  {"t": "cat1t", "d": "cat1d", "url": FA + "Southern%20Machinery%20Product/Splice%20Tape%20and%20Splice%20tools.pdf", "type": "PDF"},
  {"t": "cat2t", "d": "cat2d", "url": FA + "Southern%20Machinery%20Product/SMT%20Splicing%20cart%20and%20Splicing%20tools.pdf", "type": "PDF"},
  {"t": "cat3t", "d": "cat3d", "url": FA + "Southern%20Machinery%20Product/S3000%20Radial%20Insertion%20machine%202024.pdf", "type": "PDF"},
  {"t": "cat4t", "d": "cat4d", "url": FA + "Southern%20Machinery%20Product/AI%20SMT%20spare%20parts%20-%202020.pdf", "type": "PDF"},
  {"t": "cat5t", "d": "cat5d", "url": FA + "Southern%20Machinery%20Manual/Radial%20Feeder%20User%20Manual.pdf", "type": "PDF"}],
 "spec_evidence": {"1": "v", "2": "v", "3": "v", "4": "v", "5": "v", "6": "v", "7": "c", "8": "c", "9": "v",
                   "10": "v", "11": "c", "12": "v", "13": "c", "14": "c"},
 "ld_spec_rows": [1, 3, 4, 5, 6, 9, 10, 12],
 "disambiguation": "To be confirmed on the page: 3-hole splice size (documents differ; drawing sent with the quotation), adhesive type, horizontal (axial) machine version, anti-static properties of the black tape (not offered as ESD), colour of codes other than SCT-031000 / SCT-051000 (brown), and the codes SCT-061000, SCT-060500, SCT-021000. Colour is the tape colour only; backing (masking or kraft paper) is given in the description. Machine brand names identify compatible equipment only.",
 "howto_name": "How to splice radial component tape with an AI splice",
 "howto_tools": ["AI radial splice tape (SCT)", "Ruler", "Phone camera"],
 "service_icons": ["🔍", "✂️", "🧰", "🏭"],
 "calc_mode": "splices",
 "calc_defaults": ["", "", "", "", "1000"],
}
json.dump(P, open(os.path.join(LD, "product.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("videos self-hosted:", [v["src"] for v in found] or "none")
