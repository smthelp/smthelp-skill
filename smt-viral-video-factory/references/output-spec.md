# Output spec (per video, per language)

- `out/<ID>-<slug>-<zh|en>-9x16.mp4` — 1080×1920, 30 fps, H.264 CRF 20, AAC 192k 48 kHz stereo, 45–62 s, about −14 LUFS (−11.5 to −14.5 acceptable).
- `out/<ID>-<slug>-<zh|en>.srt` — same cues as burned subtitles.
- Picture: real machine footage only (vertical fill; landscape → centre-cropped square over blurred fill). Top-left Southern Machinery logo plate until the end card. Brand-coloured label boxes (teal #00A3B4 / olive #90A93D / gray #808080). Hook title 0–4 s; triad pop words; numbered list items; key-fact card on dimmed footage.
- Audio: TTS narration (zh Yunxi, en Andrew); **background music** = brand BGM looped from 0 s, faded in 1.5 s / out 2.5 s, sidechain-ducked under VO (bgm_volume 0.32). Voice-only when bgm is null.
- **End card (4.5 s)**: English only — logo, the video's own **slogan**, English title, WhatsApp +86 136 0256 2576, smthelp.com, "Southern Machinery · Shenzhen, since 2011". VO says the CTA (zh version in Chinese).
- Batch deliverables: Drive subfolder with 2×10 mp4 + 2×10 srt, drive_links.json, rows in videos/index.md, reply table (ID · 主题 · 口号 · 时长 · 中文版 · 英文版).
- Never publish or post. Jason reviews first.
