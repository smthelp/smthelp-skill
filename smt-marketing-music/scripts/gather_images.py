#!/usr/bin/env python3
"""Collect real Southern Machinery product photos for an MV: landing-page images + ph.smthelp.com search.
usage: gather_images.py --page-url URL --query "S3010A" --query "radial insertion" --filter "s3010|radial" --outdir dir [--max 8]
Prints one local file path per line."""
import argparse, html, io, json, os, re, urllib.parse, urllib.request
UA = {"User-Agent": "Mozilla/5.0"}
def get(u, t=60): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t).read()
def ph_search(q):
    s = get("https://ph.smthelp.com/search/images/?q=" + urllib.parse.quote(q), 30).decode("utf8", "ignore")
    out = []
    for m in re.finditer(r"data-description=\"([^\"]*)\"[^>]*data-object='([^']*)'", s):
        o = json.loads(urllib.parse.unquote(m.group(2)))
        out.append((o.get("title") or "", o["image"]["url"], int(o.get("width") or 0), int(o.get("height") or 0)))
    return out
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--page-url"); ap.add_argument("--query", action="append", default=[])
    ap.add_argument("--filter", default="."); ap.add_argument("--outdir", required=True); ap.add_argument("--max", type=int, default=8)
    a = ap.parse_args(); os.makedirs(a.outdir, exist_ok=True)
    urls = []
    if a.page_url:
        raw = get(a.page_url).decode("utf-8", "ignore")
        for c in re.findall(r'(?:src|href|content|data-src)=["\']([^"\']+\.(?:jpe?g|png|webp)(?:\?[^"\']*)?)["\']', raw, re.I):
            c = html.unescape(c)
            if not c.startswith("data:") and not re.search(r"logo|icon|favicon|flag|avatar|ytimg", c, re.I):
                urls.append(urllib.parse.urljoin(a.page_url, c).replace(".md.", "."))
    rx = re.compile(a.filter, re.I)
    for q in a.query:
        try:
            for title, u, w, h in ph_search(q):
                if rx.search(title + " " + u) and w >= 600 and h >= 400 and not re.search(r"portrait|1080x1920", title, re.I):
                    urls.append(u)
        except Exception:
            pass
    from PIL import Image
    seen, n = set(), 0
    for u in urls:
        key = re.sub(r"\.md\.", ".", u)
        if key in seen: continue
        seen.add(key)
        try:
            im = Image.open(io.BytesIO(get(u)))
        except Exception:
            continue
        if im.width < 500 or im.height < 300: continue
        im = im.convert("RGB"); fn = os.path.join(a.outdir, f"p{n:02d}.jpg"); im.save(fn, quality=92)
        print(fn); n += 1
        if n >= a.max: break
if __name__ == "__main__": main()
