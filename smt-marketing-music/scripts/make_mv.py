#!/usr/bin/env python3
"""Make a 16:9 lyric music video (MV) for a Southern Machinery product song.

- Images: product photos scraped from the product landing page (real photos only), plus optional extra images.
- Lyrics: aligned to the sung vocal with faster-whisper word timestamps (falls back to even spacing).
- Render: ffmpeg, 1920x1080 30 fps, slow zoom per photo, brand bar with logo, song title, burned-in lyrics.

usage:
  make_mv.py --audio song.mp3 --lyrics lyrics.txt --title "One Pass" --subtitle "SJF1001 Jumper Wire Feeder | Corporate Pop Rock" \
             --page-url "https://file.autoinsertion.com/dav/Product%20landing%20Page/x.html" --logo logo.png --out mv.mp4 \
             [--images a.jpg b.jpg] [--whisper-python /workspace/tools/mpt/.venv/bin/python] [--font /path/Mulish-Bold.ttf]
"""
import argparse, json, os, re, subprocess, sys, tempfile, urllib.parse, urllib.request, difflib, html

W, H = 1920, 1080


def sh(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-3000:])
        raise SystemExit(f"command failed: {cmd[:6]}")
    return r.stdout


def dur(path):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip())


def fetch_images(page_url, outdir, limit=8):
    """Download the largest real photos referenced by the landing page (img src, srcset, og:image, css url())."""
    os.makedirs(outdir, exist_ok=True)
    try:
        raw = urllib.request.urlopen(urllib.request.Request(page_url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read().decode("utf-8", "ignore")
    except Exception as e:
        print("page fetch failed", e); return []
    cands = re.findall(r'(?:src|href|content|data-src)=["\']([^"\']+\.(?:jpe?g|png|webp)(?:\?[^"\']*)?)["\']', raw, re.I)
    cands += re.findall(r'url\(["\']?([^"\')]+\.(?:jpe?g|png|webp))', raw, re.I)
    seen, files = set(), []
    for c in cands:
        c = html.unescape(c)
        if c.startswith("data:") or re.search(r"logo|icon|favicon|flag|avatar|sprite", c, re.I):
            continue
        u = urllib.parse.urljoin(page_url, c)
        if u in seen:
            continue
        seen.add(u)
        fn = os.path.join(outdir, f"img{len(files):02d}" + os.path.splitext(urllib.parse.urlparse(u).path)[1][:5])
        try:
            data = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
        except Exception:
            continue
        if len(data) < 25_000:
            continue
        open(fn, "wb").write(data)
        try:
            wh = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", fn]).strip().split(",")
            if int(wh[0]) < 500 or int(wh[1]) < 300:
                os.remove(fn); continue
        except Exception:
            os.remove(fn); continue
        files.append(fn)
        if len(files) >= limit:
            break
    return files


def lyric_lines(path):
    out = []
    for ln in open(path, encoding="utf-8").read().splitlines():
        ln = ln.strip()
        if ln and not (ln.startswith("[") and ln.endswith("]")):
            out.append(ln)
    return out


def transcribe(audio, whisper_python):
    code = r'''
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel("base.en", device="cpu", compute_type="int8")
segs, _ = m.transcribe(sys.argv[1], language="en", word_timestamps=True, vad_filter=False, beam_size=1)
words = []
for s in segs:
    for w in (s.words or []):
        words.append([w.start, w.end, w.word.strip()])
print(json.dumps(words))
'''
    try:
        out = sh([whisper_python, "-c", code, audio])
        return json.loads(out.strip().splitlines()[-1])
    except SystemExit:
        return []


def norm(t):
    return re.sub(r"[^a-z0-9 ]", "", t.lower())


def align(lines, words, total):
    """Greedy monotonic alignment of lyric lines to whisper words. Returns [(start, end, line)]."""
    res = []
    if len(words) >= max(6, len(lines)):
        wn = [norm(w[2]) for w in words]
        i = 0
        for ln in lines:
            target = norm(ln).split()
            n = max(1, len(target))
            best, bi = 0.0, None
            for j in range(i, min(len(words), i + 80)):
                cand = " ".join(wn[j:j + n])
                sc = difflib.SequenceMatcher(None, " ".join(target), cand).ratio()
                if sc > best:
                    best, bi = sc, j
            if bi is not None and best >= 0.45:
                st = words[bi][0]; en = words[min(len(words) - 1, bi + n - 1)][1]
                res.append([st, en, ln]); i = bi + n
            else:
                res.append([None, None, ln])
        known = [r for r in res if r[0] is not None]
        if len(known) >= len(lines) * 0.5:
            # interpolate missing lines between known neighbours
            for k, r in enumerate(res):
                if r[0] is None:
                    prev = next((res[q][1] for q in range(k - 1, -1, -1) if res[q][0] is not None), 2.0)
                    nxt = next((res[q][0] for q in range(k + 1, len(res)) if res[q][0] is not None), total - 2)
                    r[0], r[1] = prev + 0.2, max(prev + 1.5, min(nxt - 0.2, prev + 4))
            for k in range(len(res)):
                nxt = res[k + 1][0] if k + 1 < len(res) else total
                res[k][1] = max(res[k][1] + 0.6, res[k][0] + 1.5)
                res[k][1] = min(res[k][1], nxt - 0.05) if nxt > res[k][0] + 0.5 else res[k][1]
            return [tuple(r) for r in res], "whisper"
    # fallback: spread evenly over 8%..95% of the track
    a, b = total * 0.08, total * 0.95
    step = (b - a) / max(1, len(lines))
    return [(a + k * step, a + (k + 1) * step - 0.1, ln) for k, ln in enumerate(lines)], "even"


def ass_time(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def write_ass(cues, title, subtitle, font_name, path, total):
    esc = lambda s: s.replace("{", "(").replace("}", ")")
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,{font_name},64,&H00FFFFFF,&H00FFFFFF,&H00301A0B,&H96000000,1,0,0,0,100,100,0,0,1,4,2,2,120,120,90,1
Style: Title,{font_name},92,&H00FFFFFF,&H00FFFFFF,&H00301A0B,&H96000000,1,0,0,0,100,100,1,0,1,5,3,5,120,120,0,1
Style: Sub,{font_name},40,&H0000C8FF,&H00FFFFFF,&H00301A0B,&H96000000,1,0,0,0,100,100,1,0,1,3,2,5,120,120,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = [f"Dialogue: 1,{ass_time(0.3)},{ass_time(5.5)},Title,,0,0,0,,{{\\fad(400,500)\\pos({W//2},{H//2 - 40})}}{esc(title)}",
          f"Dialogue: 1,{ass_time(0.8)},{ass_time(5.5)},Sub,,0,0,0,,{{\\fad(400,500)\\pos({W//2},{H//2 + 60})}}{esc(subtitle)}",
          f"Dialogue: 1,{ass_time(total - 5)},{ass_time(total)},Sub,,0,0,0,,{{\\fad(400,300)\\pos({W//2},{H//2 + 40})}}Southern Machinery  |  smthelp.com  |  info@smthelp.com"]
    for st, en, ln in cues:
        ev.append(f"Dialogue: 0,{ass_time(st)},{ass_time(en)},Lyric,,0,0,0,,{{\\fad(150,150)}}{esc(ln)}")
    open(path, "w", encoding="utf-8").write(hdr + "\n".join(ev) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", required=True); ap.add_argument("--lyrics", required=True)
    ap.add_argument("--title", required=True); ap.add_argument("--subtitle", default="")
    ap.add_argument("--page-url"); ap.add_argument("--images", nargs="*", default=[])
    ap.add_argument("--logo"); ap.add_argument("--font", default="")
    ap.add_argument("--whisper-python", default="/workspace/tools/mpt/.venv/bin/python")
    ap.add_argument("--out", required=True); ap.add_argument("--work")
    a = ap.parse_args()
    work = a.work or tempfile.mkdtemp(prefix="mv_")
    os.makedirs(work, exist_ok=True)
    total = dur(a.audio)
    imgs = list(a.images)
    if a.page_url:
        imgs += fetch_images(a.page_url, os.path.join(work, "img"))
    if not imgs:
        raise SystemExit("no images: pass --images or a --page-url with photos")
    imgs = imgs[:10]
    lines = lyric_lines(a.lyrics)
    cues, mode = align(lines, transcribe(a.audio, a.whisper_python), total)
    print("alignment:", mode, len(cues), "lines")
    json.dump(cues, open(os.path.join(work, "cues.json"), "w"), indent=1)
    font_name = "Mulish"
    fontsdir = os.path.dirname(a.font) if a.font else ""
    ass = os.path.join(work, "lyrics.ass")
    write_ass(cues, a.title, a.subtitle, font_name, ass, total)
    # build per-image clips: blurred cover background + contained photo + slow zoom
    per = total / len(imgs)
    clips = []
    for k, im in enumerate(imgs):
        c = os.path.join(work, f"clip{k:02d}.mp4")
        frames = int(per * 30) + 2
        vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.18[bg];"
              f"[0:v]scale={int(W*0.80)}:{int(H*0.78)}:force_original_aspect_ratio=decrease,pad=ceil(iw/2)*2:ceil(ih/2)*2[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2-30,"
              f"zoompan=z='min(1.0+0.0006*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps=30,format=yuv420p")
        sh(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", im, "-filter_complex", vf, "-t", f"{per:.3f}", "-r", "30",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", c])
        clips.append(c)
    lst = os.path.join(work, "list.txt")
    open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
    base = os.path.join(work, "base.mp4")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", base])
    inputs = ["-i", base, "-i", a.audio]
    fc = "[0:v]drawbox=x=0:y=0:w=iw:h=96:color=0x0B1A30@0.85:t=fill"
    if a.logo:
        inputs += ["-i", a.logo]
        fc += "[v0];[2:v]scale=-1:64[lg];[v0][lg]overlay=40:16"
    subf = ass.replace(":", r"\:")
    fc += f",subtitles='{subf}'" + (f":fontsdir='{fontsdir}'" if fontsdir else "") + ",fade=t=in:st=0:d=1,fade=t=out:st=" + f"{total-1.5:.2f}:d=1.5[v]"
    sh(["ffmpeg", "-y", "-loglevel", "error"] + inputs + ["-filter_complex", fc, "-map", "[v]", "-map", "1:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart", a.out])
    print("OK", a.out, f"{total:.1f}s", len(imgs), "images")


if __name__ == "__main__":
    main()
