#!/usr/bin/env python3
"""Run ACE-Step 1.5 on the official Hugging Face Space (GPU) via gradio_client.
Same model and parameters as the local install; used when the host has no GPU / <16 GB RAM.

usage: hark_space_gen.py --caption "..." (--lyrics-file f | --instrumental) --duration 90 --out song.mp3 [--bpm 120 --key "E Major" --seed 42 --model acestep-v15-xl-turbo --lrc out.lrc]
"""
import argparse, json, os, shutil, sys, time

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--caption", required=True)
    ap.add_argument("--lyrics-file")
    ap.add_argument("--instrumental", action="store_true")
    ap.add_argument("--duration", type=float, default=90)
    ap.add_argument("--bpm", type=float, default=0)
    ap.add_argument("--key", default="")
    ap.add_argument("--seed", default="-1")
    ap.add_argument("--model", default="acestep-v15-xl-turbo")
    ap.add_argument("--thinking", action="store_true", help="let the 5Hz LM plan the song (slower, better structure)")
    ap.add_argument("--lrc", help="write lyric timestamps (LRC) here")
    ap.add_argument("--space", default=os.environ.get("ACE_SPACE", "ACE-Music/Ace-Step-v1.5"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    from gradio_client import Client
    lyrics = "[Instrumental]" if a.instrumental else open(a.lyrics_file, encoding="utf-8").read()
    c = Client(a.space, verbose=False, token=os.environ.get("HF_TOKEN") or None)
    t0 = time.time()
    seed_random = a.seed in ("-1", "", None)
    r = c.predict(
        a.model, "custom", None, "en",
        a.caption, lyrics, float(a.bpm), a.key, "4", "en" if not a.instrumental else "unknown",
        8.0, 7.0, seed_random, str(a.seed), None, float(a.duration), 1.0,
        None, None, 0.0, -1.0, "Fill the audio semantic mask based on the given conditions:", 1.0, "text2music",
        False, 0.0, 1.0, 3.0, "ode", "", "mp3",
        0.85, bool(a.thinking), 2.0, 0.0, 0.9, "NO USER INPUT",
        True, False, True, False, True, False, bool(a.lrc), 0.5, 8.0, None, [], False,
        api_name="/generation_wrapper")
    first = r[0]
    path = first.get("value") if isinstance(first, dict) else first
    if isinstance(path, dict):
        path = path.get("path")
    if not path or not os.path.exists(path):
        print("ERROR no audio", json.dumps(r[9:11], default=str)[:800]); sys.exit(1)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    shutil.copy(path, a.out)
    if a.lrc:
        lrc = r[28]
        if isinstance(lrc, dict):
            lrc = lrc.get("value")
        open(a.lrc, "w", encoding="utf-8").write(lrc or "")
    print(f"OK {a.out} {time.time()-t0:.0f}s seed={r[11]}")
    print("details:", str(r[9])[:600])

if __name__ == "__main__":
    main()
