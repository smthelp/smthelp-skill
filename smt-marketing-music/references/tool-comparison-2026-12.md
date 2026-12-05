# Open-source music generation tools: Top 3 comparison (GitHub, read 2026-12-05)

Ranking basis: GitHub stars + recent activity + "full song with vocals and English lyrics" (the requirement for product marketing songs). Magenta (19.8k stars) and Amphion (10.4k) were screened out: Magenta is a research toolkit without a lyrics-to-song model; Amphion is mainly a speech/TTS toolkit.

| | ACE-Step 1.5 (ACE-Music/ACE-Step-1.5) | YuE2 (multimodal-art-projection/YuE) | AudioCraft / MusicGen (facebookresearch/audiocraft) |
|---|---|---|---|
| GitHub stars / last push | 15.5k / 2026-11-08 | 13.9k / 2026-11-01 | 24.0k / 2026-03-03 |
| What it generates | Full songs with vocals + accompaniment from caption + lyrics; instrumental; cover, repaint, vocal-to-BGM, LoRA style training | Full songs with vocals from lyrics + style, via an editable melody/chord score; covers; agentic editing | Instrumental music from text (MusicGen), audio/SFX (AudioGen). No sung vocals or lyrics |
| Lyrics languages | 50+ incl. English | Multilingual incl. English | n/a (no vocals) |
| Install (README) | `uv sync` then `uv run acestep` (Gradio) / `acestep-api`; Python 3.11-3.12; portable packages for Win/Mac | `pip install .`; Linux, Python 3.12, NVIDIA GPU with BF16 and 24 GB VRAM | `pip install torch==2.1.0` then `pip install -U audiocraft`; Python 3.9 |
| Hardware | <4 GB VRAM (DiT-only), CPU/MPS/ROCm/XPU supported | 24 GB VRAM GPU required | GPU recommended; small model runs on CPU |
| Speed (README) | <2 s per song on A100, <10 s on RTX 3090 | Slow (multi-stage, minutes per song on GPU) | Medium |
| Quality (README claim) | "Between Suno v4.5 and Suno v5" | "Frontier song quality", strong lyric following | Good instrumentals, dated vs newer models |
| Ease of use | High: Gradio UI, REST API, Python API, auto model download, tier-aware defaults | Medium: Python API + agent skill, heavy GPU | Medium: Python API, older stack (torch 2.1) |
| License (code / weights) | MIT / MIT, commercial use allowed | Apache-2.0 code; weights CC BY-NC 4.0, companies must contact authors for commercial licence | MIT code; MusicGen weights CC BY-NC 4.0 |
| Fit for B2B product marketing music | Best: genre control over all 8 required styles, English vocals, instrumental beds for video, commercial licence | Strong quality but non-commercial weights and 24 GB GPU | BGM only, non-commercial weights, no lyrics |

## Selection: ACE-Step 1.5

1. Only one of the three whose weights allow commercial use (MIT), which matters for Southern Machinery's marketing channels (YouTube, LinkedIn, trade shows).
2. Writes full English songs with vocals and also clean instrumental beds (for voice-over videos).
3. Covers all 8 requested styles via caption tags (pop rock, EDM, orchestral, funk, country rock, synthwave, acoustic folk pop, hip hop).
4. Lightest hardware: runs DiT-only on CPU, so it works inside the Hark sandbox (no GPU) and on Jason's own PC with a mid-range GPU.

## Sandbox notes
- Host: 2 vCPU ARM Neoverse-V2, 7 GB RAM, no GPU. Default CPU dtype float32 needs ~10 GB -> OOM. Hark patch: `ACESTEP_CPU_DTYPE=bf16`.
- Loading safetensors by mmap from the JuiceFS workspace caused a Bus error; DiT checkpoint copied to local /tmp/acemodels and symlinked.
