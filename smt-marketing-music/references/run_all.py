import subprocess, sys, os, time, json
sys.path.insert(0, os.path.dirname(__file__))
import songs
M = os.path.dirname(os.path.abspath(__file__)); A = "/workspace/tools/acestep"
PY = f"{A}/.venv/bin/python"
jobs = [("bgm", songs.BGM)] + [(f"{s['n']:02d}", s) for s in songs.SONGS]
only = sys.argv[1:]
for tag, s in jobs:
    if only and tag not in only: continue
    out = f"{M}/out/{tag}.mp3"
    if os.path.exists(out): print("skip", tag, flush=True); continue
    cmd = [PY, f"{A}/hark_gen.py", "--caption", s["caption"], "--duration", "66" if tag == "bgm" else "75",
           "--bpm", str(s["bpm"]), "--key", s["key"], "--seed", str(1000 + (0 if tag == "bgm" else s["n"])), "--out", out]
    cmd += ["--instrumental"] if tag == "bgm" else ["--lyrics-file", f"{M}/lyrics/{tag}.txt"]
    t = time.time()
    with open(f"{M}/out/{tag}.log", "w") as lg:
        r = subprocess.run(cmd, stdout=lg, stderr=subprocess.STDOUT, cwd=A)
    print(tag, "rc", r.returncode, f"{time.time()-t:.0f}s", flush=True)
