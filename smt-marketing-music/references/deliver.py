import os, sys, json, shutil, subprocess, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import songs
M = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(M, "..", "..", "output", "music")
U = "/workspace/skills-library/smt-marketing-music/scripts/upload_webdav.sh"
os.makedirs(OUT, exist_ok=True)
man = json.load(open(f"{M}/delivered.json")) if os.path.exists(f"{M}/delivered.json") else {}
for s in songs.SONGS:
    n = s["n"]; style = re.sub(r"[^A-Za-z0-9]+", "-", s["style"]).strip("-")
    base = f"Southern-Machinery-{s['slug']}-Marketing-Song-{n:02d}-{style}"
    for src, name in [(f"{M}/out/{n:02d}.mp3", base + ".mp3"), (f"{M}/mv/{n:02d}.mp4", base + "-Music-Video-16x9.mp4")]:
        if not os.path.exists(src) or man.get(name, {}).get("mtime") == os.path.getmtime(src): continue
        dst = os.path.join(OUT, name); shutil.copy(src, dst)
        r = subprocess.run(["bash", U, dst, "SMT%20Audio/" + name], capture_output=True, text=True).stdout
        man[name] = dict(mtime=os.path.getmtime(src), result=r.strip().replace("\n", " "), url="https://file.autoinsertion.com/public/SMT%20Audio/" + name, song=n)
        print(name, r.strip().replace("\n", " "), flush=True)
json.dump(man, open(f"{M}/delivered.json", "w"), indent=1)
