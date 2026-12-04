---
name: smt-marketing-short-video
description: Make a narrated, subtitled product-marketing short video (9:16 / 16:9 / 1:1 mp4) for a Southern Machinery SMT/THT product with MoneyPrinterTurbo (open-source, MIT), from a script plus branded frames built from ph.smthelp.com / product photos, then upload the mp4 to file.autoinsertion.com (e.g. SMT Audio). Use when Jason asks for 产品营销短视频, 短视频, product video, Shorts/Reels/TikTok clip, or video from a white paper, manual or landing page.
metadata:
  version: 1.0.1
  updated: 2026-12-04
  engine: harry0703/MoneyPrinterTurbo (PyPI "mpt" 1.3.11)
---

# SMT Marketing Short Video

Engine: MoneyPrinterTurbo CLI (`mpt cli`). Why this tool: see `references/tool-comparison-2026-12.md`.

## Workflow
1. **Install once**: `bash scripts/install.sh /workspace/tools/mpt` (venv + `pip install mpt`; needs Python >= 3.11 and ffmpeg; no GPU, no API key for Edge TTS).
2. **Script** (English default, 120-160 words = 50-65 s): six beats - attention question, the pain, the method, the product (verified facts only), proof/open points, next step (info@smthelp.com / WhatsApp). Numbers only from the source document; never price, lead time, yield, customer names. Example: `references/example-script-pip-jumper.txt`.
3. **Frames**: 6-10 branded 1080x1920 JPGs (logo header, kicker, headline, bullets, product photo card, contact footer; leave y 1500-1800 free for subtitles; finally shrink each frame to 88 % on a navy canvas, because zoom motion crops ~5 % per edge and would cut the logo). Use real Southern Machinery photos (ph.smthelp.com, product files) - never AI-invented machines. Template: `scripts/make_frames_example_pip.py` (fonts Mulish; use Ø not φ). Optional: add own mp4 clips to the folder.
4. **Render**: `bash scripts/render.sh script.txt frames/ 9:16` (sequential, zoom motion, fade-in, Edge TTS voice en-US-AndrewNeural-Male, subtitles BeVietnamPro-Bold 54 px at 80 %, no BGM - the bundled songs come from YouTube and are not cleared for commercial use). `--task-id` must be a UUID; `--video-clip-duration` is an integer. Make frames x clip seconds >= voice-over + 2 s, or the last (CTA) frame is cut - add a closing brand line to the script if needed. ~25 s per image on CPU, ~7 min for 9 frames.
5. **Check**: ffprobe duration/size; extract 3 frames and look at them (subtitle overlap, cropping).
6. **Deliver**: rename to SEO name `Southern-Machinery-<Product>-<Topic>-Marketing-Short-<aspect>-<lang>.mp4`, upload with `bash scripts/upload_webdav.sh <file> "SMT%20Audio/<name>.mp4"`, confirm `https://file.autoinsertion.com/public/SMT%20Audio/<name>.mp4` returns 200.

## Rules
- Facts in the voice-over must match the source; unknowns are not voiced.
- Third-party brands (Fuji, Panasonic, JUKI, IPC) only as compatibility/standard references.
- Paid AI video providers inside MoneyPrinterTurbo (Seedance, WaveSpeed, MiniMax ...) need Jason's OK before any `--confirm-*-charge` flag.

## Version history
- 1.0.1 (2026-12-04) - safe area, integer clip length, CTA timing.
- 1.0.0 (2026-12-04) - first build: THT jumper wire PIP design guideline short (9:16, EN).
