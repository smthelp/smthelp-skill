# Feedback log (Jason) → rules

| Date | Jason said | Rule now in the skill |
|---|---|---|
| 2026-11-29 | 「按方案生成」 after the storyboard | Plan first, generate on explicit go. |
| 2026-11-29 | 同样的方法再生成 10 个不同主题的版本，把背景音去掉，仅仅保留解说人声 | Batches of 10, zh+en; `bgm: null` = voice only. |
| 2026-11-30 | 请把背景音乐调整为…Innovating for the Future of EMS Manufacturing.mp3 再创作新的 10 个更高价产品营销视频 | BGM from Jason's link, ducked; higher-priced machines get priority over accessories. |
| 2026-11-30 | 请更换使用…Powering the EMS Future (The Southern Machinery Anthem).mp3，结尾的 CTA 图片把中文去掉和根据视频的内容创作不同的营销口号 Slogan | Current default BGM = Anthem; end card English only with a per-video slogan. |
| 2026-11-30 | (QA finding) htwy/宏拓伟业 machines in the source folder; logos missed by catalog | Exclude other-maker footage by keyword + `--check-plan` visual pass. |
| 2026-11-30 | (QA finding) V013/V021 video shorter than audio | Engine loops short windows; `build.py check` gate. |
