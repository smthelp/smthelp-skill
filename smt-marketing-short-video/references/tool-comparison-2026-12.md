# Open-source text-to-video tools - selection of 2026-12-04

GitHub data read via API on 2026-12-04 (stars / last push / licence / open issues).

| Rank | Repo | Stars | Last push | Licence | Install | Marketing-short fit |
|---|---|---|---|---|---|---|
| 1 | harry0703/MoneyPrinterTurbo | 147,473 | 2026-12-03 | MIT | `pip install mpt`, Docker, desktop app; CPU only OK; Python 3.11+ | Script -> TTS -> subtitles -> clips -> mp4, 9:16/16:9/1:1, local images/videos, CLI + API, batch |
| 2 | OpenMontageInc/OpenMontage | 85,379 | 2026-12-01 | AGPL-3.0 | git clone + `make setup`; Python 3.10+, FFmpeg, Node 22+, needs an AI coding assistant to drive it | Agentic pipelines (Remotion/HyperFrames), strong motion graphics, heavier setup, AGPL |
| 3 | YILS-LIN/short-video-factory | 6,387 | 2026-11-26 | AGPL-3.0 | Desktop installer from Releases only; no CLI | Built for product-marketing shorts, but GUI-only, cannot be automated headless |

Screened out: Open-Sora (29,980, Apache-2.0, last push 2026-04), Wan2.1 (17,557), HunyuanVideo (12,872), LTX-Video (11,599), CogVideo (13,245) - true diffusion text-to-video models, need large NVIDIA GPUs, generate 5-10 s generic clips with no narration/subtitles and cannot show a real Southern Machinery product accurately. ShortGPT (8,240, last push 2025-02) - stale. Remotion (77,487) - framework, not a tool; licence restricts company use.

Choice: MoneyPrinterTurbo - MIT, most stars, daily commits, pip install, CPU-only, free Edge TTS, accepts our own product photos/clips so the video shows the real machine (no AI-invented hardware).
