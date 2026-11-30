"""Footage catalog helper. Makes one contact sheet per clip (12 frames) and a combined review image per 6 clips,
so an agent can LOOK and write <catalog>.json (schema: references/footage-catalog.md).
Usage: python3 catalog_sheets.py <footage_dir> <out_dir>
Also: python3 catalog_sheets.py --check-plan plan.json <footage_dir> <out_dir>  -> one 600x400 frame per clip used in plan (final logo check)."""
import json, os, subprocess, sys
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
def sheets(fd, od):
    os.makedirs(od, exist_ok=True); files = sorted(x for x in os.listdir(fd) if x.lower().endswith(".mp4"))
    for f in files:
        d = dur(os.path.join(fd, f)); fps = 12 / max(d, 0.5)
        subprocess.run(["ffmpeg","-v","error","-y","-i",os.path.join(fd,f),"-vf",
            f"fps={fps},scale=200:356:force_original_aspect_ratio=decrease,pad=200:356:(ow-iw)/2:(oh-ih)/2,tile=12x1,drawtext=text='{f} {d:.1f}s':fontcolor=red:fontsize=20:x=5:y=5",
            "-frames:v","1","-update","1",os.path.join(od,f[:-4]+".jpg")])
    for g in range(0, len(files), 6):
        ins = sum([["-i", os.path.join(od, f[:-4]+".jpg")] for f in files[g:g+6]], [])
        n = len(ins)//2
        subprocess.run(["ffmpeg","-v","error","-y"]+ins+["-filter_complex","".join(f"[{i}]" for i in range(n))+f"vstack={n}" if n>1 else "null",
                        "-frames:v","1","-update","1",os.path.join(od,f"review_{g//6:03d}.jpg")])
    print(len(files), "clips ->", od)
def check_plan(plan, fd, od):
    os.makedirs(od, exist_ok=True); u = {}
    for sh in json.load(open(plan)).values():
        for s in sh:
            for it in s["items"]: u.setdefault(it["file"], it)
    fs = sorted(u)
    for i, f in enumerate(fs):
        it = u[f]; a, b, c, d = it["crop"]
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(it["start"]+0.8),"-i",fd+f,"-frames:v","1","-vf",
            f"crop=iw*{c-a}:ih*{d-b}:iw*{a}:ih*{b},scale=600:400:force_original_aspect_ratio=decrease,pad=600:400:(ow-iw)/2:(oh-ih)/2,drawtext=text='{f}':fontcolor=red:fontsize=24:x=5:y=5",
            "-update","1",os.path.join(od,f"{i:03d}.png")])
    for g in range(0, len(fs), 12):
        ids = list(range(g, min(len(fs), g+12))); ins = sum([["-i", os.path.join(od, f"{k:03d}.png")] for k in ids], [])
        lay = "|".join(f"{(j%3)*600}_{(j//3)*400}" for j in range(len(ids)))
        subprocess.run(["ffmpeg","-v","error","-y"]+ins+["-filter_complex","".join(f"[{j}]" for j in range(len(ids)))+f"xstack=inputs={len(ids)}:layout={lay}:fill=black",
                        "-frames:v","1","-update","1",os.path.join(od,f"plan_sheet_{g//12}.jpg")])
    print(len(fs), "clips in plan ->", od)
if __name__ == "__main__":
    if sys.argv[1] == "--check-plan": check_plan(sys.argv[2], sys.argv[3].rstrip("/")+"/", sys.argv[4])
    else: sheets(sys.argv[1], sys.argv[2])
