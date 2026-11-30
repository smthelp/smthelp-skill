# Versioning & maintenance

- SemVer in `VERSION` + `SKILL.md` front matter. PATCH = wording/rule tweak or bug fix that keeps outputs compatible; MINOR = new input/output option (new language, new shot kind, new card), new default (e.g. BGM); MAJOR = output format change (ratio, structure).
- Every Jason feedback → feedback-log.md row the same day → rule in SKILL.md/references → bump → append to changelog.md → `git add smt-viral-video-factory && git commit && git push` (only this folder).
- Regression before pushing engine changes: render one video of `examples/odd-form-insertion-batch4` with its project.json, run `build.py check` + `qc.py`, compare against the previous cut (duration ±0.1 s, same clips).
- Keep machine-specific facts out of the skill: they live in each batch's facts.md and Jason's Drive AGENTS.md.
- Related skills: `smt-viral-short-video-remake` (single-video storyboard / AI-prompt path), `smt-product-video-rebrand` (16:9 4K YouTube), `douyin-video-harvester` (collecting reference/supplier clips), `wechat-channels-wx-download` (视频号 downloads on Jason's Mac).
