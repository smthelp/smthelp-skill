import subprocess, sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import songs
M = os.path.dirname(os.path.abspath(__file__)); S = "/workspace/skills-library/smt-marketing-music/scripts"
n = int(sys.argv[1]); s = songs.SONGS[n - 1]; q, f = songs.IMG[n]
page = "https://file.autoinsertion.com/dav/Product%20landing%20Page/" + s["page"]
imgdir = f"{M}/mv/img{n:02d}"
imgs = sorted(glob.glob(f"{imgdir}/p*.jpg"))
if len(imgs) < 3:
    cmd = ["python3", f"{S}/gather_images.py", "--page-url", page, "--filter", f, "--outdir", imgdir, "--max", "8"]
    for x in q: cmd += ["--query", x]
    imgs = subprocess.run(cmd, capture_output=True, text=True).stdout.split()
extra = sorted(glob.glob(f"{M}/../video-pip/frames/0[2-8].jpg")) if n == 1 else []
allimgs = (imgs + extra)[:10]
print("images", len(allimgs), flush=True)
cmd = ["python3", f"{S}/make_mv.py", "--audio", f"{M}/out/{n:02d}.mp3", "--lyrics", f"{M}/lyrics/{n:02d}.txt",
       "--title", songs.TITLE[n], "--subtitle", f"{s['product']}  |  {s['style']}", "--images", *allimgs,
       "--logo", f"{M}/../brand/logo.png", "--font", f"{M}/../brand/fonts/Mulish-Bold.ttf", "--work", f"{M}/mv/w{n:02d}", "--out", f"{M}/mv/{n:02d}.mp4"]
r = subprocess.run(cmd)
sys.exit(r.returncode)
