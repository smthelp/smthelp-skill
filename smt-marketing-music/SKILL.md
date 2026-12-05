---
name: smt-marketing-music
description: Write and generate English product-marketing songs (mp3) and lyric MVs (16:9 mp4) for Southern Machinery SMT/THT products with ACE-Step 1.5 (open-source, MIT, commercial use OK), plus instrumental background beds for marketing videos; upload to file.autoinsertion.com/SMT Audio. Use when Jason asks for 产品营销音乐, 歌曲, 背景音乐/BGM, MV, jingle, or music from a landing page.
metadata:
  version: 1.0.1
  updated: 2026-12-05
  engine: ACE-Music/ACE-Step-1.5 (MIT), DiT acestep-v15-turbo
---

# SMT Marketing Music (ACE-Step 1.5)

Why this engine: `references/tool-comparison-2026-12.md` (ACE-Step 1.5 vs YuE2 vs AudioCraft). Only ACE-Step has MIT weights (commercial use), English vocals, instrumental beds and all 8 house styles.

## Style cycle (Jason, 2026-12-05)
Songs are assigned in this order, then repeat from 1:
1 Corporate Pop Rock -> 2 Electronic/EDM Corporate -> 3 Cinematic Orchestral Corporate -> 4 Funk Groove -> 5 Country Rock -> 6 Synthwave -> 7 Acoustic Folk Pop -> 8 Hip-Hop/Rap -> 1 ...
Caption tags per style: see `references/example-songs-southern-machinery.py`.

## Workflow
1. **Install once**: `bash scripts/install.sh /workspace/tools/acestep` (clone, CPU or CUDA torch, deps, checkpoints: DiT turbo 4.8 GB, Qwen3 text encoder 1.2 GB, VAE 0.3 GB; applies `patches/acestep-cpu-lowmem.patch`).
2. **Facts**: pull 3-5 benefit facts from the product landing page (`https://file.autoinsertion.com/dav/Product%20landing%20Page/<file>.html`). Only numbers that the page states.
3. **Lyrics** (English): Verse / Pre-Chorus / Chorus / Verse / Chorus (/ Bridge / Outro), 16-24 lines for ~80 s. Tell the story from the EMS floor (the pain, what changes for operators, line, quality, traceability). No prices, no "buy now", no "contact us"; product name at most once. Section tags in [brackets].
4. **Generate**: `python hark_gen.py --caption "<style tags, instruments, vocal, mood, bpm>" --lyrics-file l.txt --duration 80 --bpm 124 --key "E Major" --seed 1001 --out song.mp3`; BGM bed: `--instrumental --duration 66`. Two processes: stage 1 DiT -> latents, stage 2 VAE decode (keeps RAM < 7 GB).
   - CPU host (2 vCPU / 8 GB, Hark sandbox): bf16 + int8 DiT, text encoder freed before diffusion; ~12 min for 66 s, ~15 min for 80 s. A Hark background shell job stops at 20 min: run one song per job (75 s songs take 15-18 min). If the job is cut after `LATENTS_SAVED`, finish with `python hark_gen.py --stage-decode out.mp3.latents.pt out.mp3` (~3 min). Never run two generations at once.
   - GPU host: `ACESTEP_CPU_DTYPE` is ignored; seconds per song.
   - Hosted GPU alternative: `.venv-client/bin/python hark_space_gen.py ...` (official HF Space ACE-Music/Ace-Step-v1.5, XL turbo + LM + LRC). Needs `HF_TOKEN` (anonymous ZeroGPU quota runs out fast).
5. **Images**: `python3 scripts/gather_images.py --page-url <page> --query <model> --query <type> --filter "<model|type regex>" --outdir img/` (landing page photos + ph.smthelp.com search; add sibling landing pages when a page has < 4 photos).
6. **MV**: `python3 scripts/make_mv.py --audio song.mp3 --lyrics l.txt --title "<song>" --subtitle "<product> | <style>" --page-url <landing page dav url> --logo logo.png --font Mulish-Bold.ttf --out mv.mp4` - real product photos from the page, each sung whisper segment is mapped to the closest written lyric line (lines the model skipped are not shown), title card 0-5.5 s, end card with contact, 1920x1080; ~2 min per MV on CPU.
7. **Background music for a voice-over video**: instrumental bed, mixed under the voice with ducking:
   `ffmpeg -i video.mp4 -i bgm.mp3 -filter_complex "[1:a]atrim=0:<len>,volume=0.42,afade=in:d=1.5,afade=out:st=<len-3>:d=3[bg];[bg][0:a]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=400[d];[0:a][d]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]" -map 0:v -map "[a]" -c:v copy -c:a aac out.mp4`
8. **Deliver**: SEO names `Southern-Machinery-<Model>-<Product>-Marketing-Song-<NN>-<Style>.mp3` and `...-Music-Video-16x9.mp4`; `bash scripts/upload_webdav.sh <file> "SMT%20Audio/<name>"`; confirm public 200/206.

## Rules
- Lyrics facts must match the landing page; nothing invented (no customer names, yields, prices).
- Generated music is AI-made: keep a note in the video description when publishing if the platform asks for AI disclosure.
- Never use the MoneyPrinterTurbo bundled songs (YouTube-sourced, not cleared).
- Publishing to social channels needs Jason's review first.

## Version history
- 1.0.1 (2026-12-05) - gather_images.py, segment-based lyric alignment, 20-min job cap / resume decode notes.
- 1.0.0 (2026-12-05) - first build: 8 product songs (style cycle 1-8), MVs, PIP short BGM.
