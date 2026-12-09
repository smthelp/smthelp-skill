#!/usr/bin/env python3
"""Inline the own promo + Shorts videos into the built landing page (single file, no external video).

usage: embed_videos.py <built.html> [--out <file>] [--raw] [--video-dir <dir>] [--width-h 720] [--width-v 480] [--crf 28]

For every <video data-own="<mp4>" src="videos/<mp4>"> written by build_page_ext.py:
  * takes <kit>/out/video/<mp4> (default video dir),
  * re-encodes a web copy (H.264 CRF 28, AAC 96k, +faststart; landscape 720 px wide, vertical 480 px wide)
    unless --raw (then the original file is embedded byte for byte),
  * replaces src with data:video/mp4;base64,... and adds a poster frame (data:image/jpeg) taken at 3 s,
  * adds one small script that turns the data: URI into a Blob URL on load (smoother seeking).
Writes the result to --out (default: overwrite the input). Idempotent: already-embedded videos are skipped.
Exit 1 if a referenced mp4 is missing.
"""
import argparse, base64, os, re, subprocess, sys, tempfile
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("html"); ap.add_argument("--out"); ap.add_argument("--raw", action="store_true")
ap.add_argument("--video-dir", default=os.path.join(KIT, "out", "video"))
ap.add_argument("--width-h", type=int, default=720); ap.add_argument("--width-v", type=int, default=480); ap.add_argument("--crf", type=int, default=28)
a = ap.parse_args()
h = open(a.html, encoding="utf-8").read()
tags = re.findall(r'<video [^>]*data-own="([^"]+)"[^>]*>', h)
if not tags: sys.exit("no <video data-own=...> elements found")
tmp = tempfile.mkdtemp()
def probe(p, what):
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", what, "-of", "csv=p=0", p],
                          capture_output=True, text=True).stdout.strip()
done = 0
for f in dict.fromkeys(tags):
    old = f'src="videos/{f}"'
    if old not in h: print("skip (already embedded):", f); continue
    p = os.path.join(a.video_dir, f)
    if not os.path.exists(p): sys.exit(f"missing video: {p}")
    w, hh = [int(x) for x in probe(p, "stream=width,height").split(",")[:2]]
    if a.raw:
        data = open(p, "rb").read()
    else:
        tw = a.width_v if hh > w else a.width_h
        o = os.path.join(tmp, f)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-vf", f"scale='min({tw},iw)':-2", "-c:v", "libx264", "-crf", str(a.crf),
                        "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", o], check=True)
        data = open(o, "rb").read()
    pj = os.path.join(tmp, f + ".jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "3", "-i", p, "-frames:v", "1", "-vf", "scale='min(720,iw)':-2", "-q:v", "6", pj], check=True)
    poster = "data:image/jpeg;base64," + base64.b64encode(open(pj, "rb").read()).decode()
    uri = "data:video/mp4;base64," + base64.b64encode(data).decode()
    h = h.replace(old, f'poster="{poster}" src="{uri}"')
    print(f"embedded {f}: source {os.path.getsize(p)/1e6:.1f} MB -> embedded {len(data)/1e6:.1f} MB ({'raw' if a.raw else 're-encoded'})")
    done += 1
JS = ('<script>/* own videos: data: URI -> Blob URL */(function(){document.querySelectorAll("video[data-own]").forEach(function(v){'
      'var s=v.getAttribute("src")||"";if(s.indexOf("data:video/mp4;base64,")!==0)return;try{var d=atob(s.slice(22)),u=new Uint8Array(d.length);'
      'for(var i=0;i<d.length;i++)u[i]=d.charCodeAt(i);v.src=URL.createObjectURL(new Blob([u],{type:"video/mp4"}));}catch(e){}});})();</script>\n')
if done and "own videos: data: URI" not in h:
    h = h.replace("</body>", JS + "</body>", 1)
out = a.out or a.html
open(out, "w", encoding="utf-8").write(h)
left = re.findall(r'src="videos/[^"]+"', h)
print(f"wrote {out} ({os.path.getsize(out)/1e6:.1f} MB); external video refs left: {len(left)}")
sys.exit(1 if left else 0)
