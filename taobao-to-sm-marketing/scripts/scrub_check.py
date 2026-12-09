#!/usr/bin/env python3
"""Gate: fail if any never-publish term appears in a kit's marketing outputs.

usage: scrub_check.py <kit_dir> [--terms FILE ...] [--extra term ...] [--visible-text] [--allow FILE] [--paths out/x out/y]
  --terms         term lists (default: the skill's config/never_publish.txt, plus <kit>/config/never_publish.txt if present)
  --visible-text  check only what a reader can see: HTML text + alt/title/aria-label/placeholder/content attributes and
                  script string literals (i18n), PPTX <a:t> text (slides + notes); markup, CSS, URLs and ids are ignored
  --allow         file of "file-glob|term" lines = accepted exceptions (e.g. "*.pptx|lead-time" for the fixed
                  After-sales template slide); default <kit>/config/scrub_allow.txt if present
Scanned under <kit>/out/ (or --paths): .html .htm .pptx .srt .txt .json .md .csv .pdf (pdftotext); out/quote/ is skipped
(prices belong there). Poster PNGs cannot be read: make_posters.py writes <poster>.texts.json beside them, which is scanned.

Matching rules (learned on real kits):
  * every data: URI is removed first, any MIME (data:video/mp4;base64,...) - base64 video produced false hits (1688, RMB, CNY)
  * a term that starts/ends with a LETTER only matches when the neighbouring character is not a letter
    ("Accio" must not hit Spanish "accionadas", "abc" must not hit inside a word); CJK, digits and symbols match as substrings
  * case-insensitive
Exit 1 when any file fails."""
import sys, os, re, zipfile, argparse, fnmatch, subprocess, html as H
here = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("kit"); ap.add_argument("--terms", nargs="*"); ap.add_argument("--extra", nargs="*", default=[])
ap.add_argument("--visible-text", action="store_true"); ap.add_argument("--allow"); ap.add_argument("--paths", nargs="*")
a = ap.parse_args()
tf = a.terms or [os.path.join(here, "..", "config", "never_publish.txt")]
kt = os.path.join(a.kit, "config", "never_publish.txt")
if not a.terms and os.path.exists(kt): tf.append(kt)
terms = sorted({l.strip() for f in tf for l in open(f, encoding="utf-8") if l.strip() and not l.startswith("#")} | set(a.extra))
af = a.allow or os.path.join(a.kit, "config", "scrub_allow.txt")
ALLOW = [tuple(l.strip().split("|", 1)) for l in open(af, encoding="utf-8") if "|" in l and not l.startswith("#")] if os.path.exists(af) else []

def pattern(term):
    e = re.escape(term)
    if term[:1].isascii() and term[:1].isalpha(): e = r"(?<![A-Za-z])" + e
    if term[-1:].isascii() and term[-1:].isalpha(): e = e + r"(?![A-Za-z])"
    return re.compile(e, re.I)
PATS = [(t, pattern(t)) for t in terms]
DATA = re.compile(r"data:[a-z0-9.+-]+/[a-z0-9.+-]+(?:;[a-z0-9=.+-]+)*;base64,[A-Za-z0-9+/=\s]+", re.I)

def visible_html(t):
    t = re.sub(r"<style\b.*?</style>", " ", t, flags=re.S | re.I)
    lits = []
    for s in re.findall(r"<script\b[^>]*>(.*?)</script>", t, flags=re.S | re.I):     # i18n dictionaries live in scripts
        lits += re.findall(r'"((?:[^"\\]|\\.){2,})"', s)
    t = re.sub(r"<script\b.*?</script>", " ", t, flags=re.S | re.I)
    attrs = re.findall(r'\b(?:alt|title|aria-label|placeholder|content)="([^"]*)"', t)
    t = re.sub(r"<[^>]+>", " ", t)
    lits = [l for l in lits if not re.fullmatch(r"[\w./:#?&=%-]+", l)]           # drop ids, urls, selectors
    return H.unescape(" ".join([t] + attrs + lits))

def texts(p):
    if p.endswith(".pptx"):
        with zipfile.ZipFile(p) as z:
            xml = " ".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist() if n.endswith(".xml"))
        return " ".join(re.findall(r"<a:t>([^<]*)</a:t>", xml)) if a.visible_text else xml
    if p.endswith(".pdf"):
        r = subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True)
        return r.stdout
    t = DATA.sub(" ", open(p, encoding="utf-8", errors="ignore").read())
    if a.visible_text and p.endswith((".html", ".htm")): t = visible_html(t)
    return t

roots = [os.path.join(a.kit, x) for x in a.paths] if a.paths else [os.path.join(a.kit, "out")]
bad = 0; n = 0
for base in roots:
    walk = [(os.path.dirname(base), [], [os.path.basename(base)])] if os.path.isfile(base) else os.walk(base)
    for root, _, files in walk:
        if os.sep + "quote" in root + os.sep and not a.paths: continue
        for f in files:
            if not f.lower().endswith((".html", ".htm", ".pptx", ".srt", ".txt", ".json", ".md", ".csv", ".pdf")): continue
            p = os.path.join(root, f); t = texts(p); n += 1
            hits = sorted({term for term, rx in PATS if rx.search(t)
                           and not any(fnmatch.fnmatch(f, g) and term.lower() == x.lower() for g, x in ALLOW)})
            if hits: bad += 1; print(f"FAIL {os.path.relpath(p, a.kit)}: {', '.join(hits)}")
print(f"OK: no never-publish terms in {n} files ({len(terms)} terms{', visible text' if a.visible_text else ''})" if not bad else f"{bad} of {n} file(s) failed")
sys.exit(1 if bad else 0)
