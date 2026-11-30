"""Voice-over per shot with edge-tts. Usage (inside batch dir): python3 <skill>/scripts/tts.py
Writes tts/<ID>_<lang><NN>.mp3 and tts/durations.json. Re-run is incremental (existing files kept).
If edge-tts fails on proxy auth, run with: env -u HTTP_PROXY -u HTTPS_PROXY -u http_proxy -u https_proxy -u ALL_PROXY -u all_proxy"""
import asyncio, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common, edge_tts
cfg = common.load("."); S = common.specs(".")
os.makedirs("tts", exist_ok=True)
async def one(text, lang, p):
    if os.path.exists(p) and os.path.getsize(p) > 0: return
    t = text
    for a, b in cfg["pronunciations"].get(lang, []): t = t.replace(a, b)
    voice, rate = cfg["voices"][lang]
    for k in range(4):
        try:
            await edge_tts.Communicate(t, voice, rate=rate).save(p); return
        except Exception as e:
            print("retry", p, str(e)[:80]); await asyncio.sleep(2 + 2 * k)
    raise SystemExit(f"TTS failed: {p}")
async def go():
    out = {}
    for v in S.V:
        for i, s in enumerate(v["shots"]):
            for lang in cfg["languages"]:
                if not s.get(lang): continue
                p = f"tts/{v['id']}_{lang}{i+1:02d}.mp3"; await one(s[lang], lang, p)
                out[p] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    json.dump(out, open("tts/durations.json", "w"), indent=0); print("tts files:", len(out))
asyncio.run(go())
