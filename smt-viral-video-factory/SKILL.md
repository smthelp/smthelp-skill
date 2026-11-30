---
name: smt-viral-video-factory
description: 爆款短视频结构 → Southern Machinery 产品营销短视频批量工厂。Jason 给出爆款视频链接 + 产品源素材（Google Drive）+ 主题，就按同一套方法稳定产出 10 条/批、中英双语、9:16、实机画面、品牌标签与字幕、品牌背景音乐（旁白压低）、每条独立英文 Slogan 结尾 CTA 的营销短视频，并交付到 Drive。Use when Jason asks to remake / 复刻 / 改编 a viral short video into product marketing videos, or says "再做 N 条/再生成一批/同样方法".
version: 1.0.0
---

# smt-viral-video-factory v1.0.0

The method proven in project "🎬 Southern Machinery 爆款视频改编" (V001–V031, 2026-11-29/30), turned into a repeatable pipeline.

```
爆款链接 ─breakdown→ beat template (10 shots)
Drive 素材 ─download→ footage/ ─catalog_sheets + LOOK→ catalog.json (clean windows, crops, tags)
Drive 资料 ─read→ facts.md (approved / case-only / forbidden)
主题 ×10 ─write→ specs.py ─tts.py→ VO ─cards.py→ logo + slogan end cards
build.py plan → catalog_sheets --check-plan (LOOK) → build.py render (4–5/call) → build.py check → qc.py (LOOK)
upload_drive.sh → Drive subfolder + table to Jason → feedback-log → skill update
```

## 1. Trigger
- Jason sends a 视频号/抖音/YouTube link (or file) and asks to 复刻/改编/参考结构 for Southern Machinery marketing.
- "同样的方法再生成 N 个 / 再做一批 / 第 N 批 / 换背景音乐 / 换口号" on an existing batch.
- Not for: single storyboard or AI-generated (Seedance) prompts → `smt-viral-short-video-remake`; 16:9 4K YouTube explainers → `smt-product-video-rebrand`; collecting clips from a Douyin account → `douyin-video-harvester`.

## 2. Inputs (full spec: references/input-spec.md)
Required: reference video link/file · product source material (Drive folder: footage + AGENTS.md/catalogue/spec PDFs) · theme(s) or product line.
Optional: style (length 45–60 s default, 9:16, zh+en), brand preferences (BGM mp3 link, slogan tone, CTA, colours), exclusions (brands, customers, clips, earlier batches).
Ask ≤ 2 questions, only for what changes the output (which product line; where the footage is). Start rendering only on Jason's explicit go.

## 3. Outputs (full spec: references/output-spec.md)
Per video × language: `<ID>-<slug>-<zh|en>-9x16.mp4` (1080×1920, ~−14 LUFS, burned labels + subtitles, logo plate, **BGM ducked under VO**, **4.5 s English-only end card with the video's own Slogan + WhatsApp +86 136 0256 2576 · smthelp.com**) + `.srt`.
Per batch: Drive subfolder, drive_links.json, rows in videos/index.md, reply table (ID · 主题 · 口号 · 时长 · 中文版 · 英文版) + list of compromises.

## 4. Run
```bash
SK=/workspace/skills/smthelp-skill/smt-viral-video-factory
bash $SK/scripts/setup.sh                                   # deps + static CJK font for libass
bash $SK/scripts/new_batch.sh <project>/videos/batchN       # project.json + specs.py templates
# fill project.json (footage_dir, catalog, bgm, exclusions, avoid_plans) and specs.py (10 videos)
cd <project>/videos/batchN
env -u HTTP_PROXY -u HTTPS_PROXY -u http_proxy -u https_proxy -u ALL_PROXY -u all_proxy python3 $SK/scripts/tts.py
python3 $SK/scripts/cards.py && python3 $SK/scripts/build.py plan
python3 $SK/scripts/catalog_sheets.py --check-plan plan.json <footage_dir> chk   # LOOK at chk/plan_sheet_*.jpg
python3 $SK/scripts/build.py render V001 V002 V003 V004 V005   # background job; then the next 5
python3 $SK/scripts/build.py check && python3 $SK/scripts/qc.py V001 …            # LOOK at qc_*.jpg
bash $SK/scripts/upload_drive.sh <writable parent folder id> "Viral remake batch N (…)"
```
Worked example: `examples/odd-form-insertion-batch4/` (project.json + specs.py of V022–V031).

## 5. Shot template (keep the reference beat order)
hook 3–4 s (title + question) → triad 2.5 s (3 pop words, no VO) → normal ×2 (variety / pain) → card (key fact on dimmed footage) → normal ×2 (spec paired with case/measured value; method/QC proof) → list (4–6 numbered items) → normal (offer / next step) → end card (slogan + CTA). Shot length = VO length + 0.45 s.

## 6. Hard rules
1. Facts only from Jason's material (facts.md with source per line). Rated spec always paired with a measured/case figure or "measure on your board". Case numbers say "customer case". No customer names, no AI/zero-defect/fastest/guaranteed payback, no unsourced percentages; "replaces X workers" never.
2. Real machine footage for every machine shot. No other makers' logos or machines (htwy/宏拓伟业, IST, supplier brands), watermarks, faces, burned-in captions, customer names/logos. Exclude by catalog keywords **and** by the `--check-plan` visual pass.
3. Brand: Southern Machinery logo, teal #00A3B4 / olive #90A93D / gray #808080, CTA WhatsApp +86 136 0256 2576 · smthelp.com. End card English only, one claim-free slogan per video (≤ 7 words).
4. Borrow structure only from the reference: no footage, lines or music from it.
5. Deliver to Drive/workspace only; never publish. If the target Drive folder is read-only, use a writable parent and say so.
6. Say "已生成" only for files that exist and passed `build.py check` and QC.

## 7. Upgrade & maintenance
- Read `references/feedback-log.md` first every run; Jason's new feedback → a row there the same day → rule in this file/references → bump (references/versioning.md) → changelog → commit/push only this folder.
- Engine changes: regression-render one example video, `build.py check` + `qc.py`.
- Propose improvements to Jason when a run reveals one.

Read: references/method.md · input-spec.md · output-spec.md · footage-catalog.md · qa-checklist.md · feedback-log.md · versioning.md
