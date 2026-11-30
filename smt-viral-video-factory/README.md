# smt-viral-video-factory

Viral short-video structure → batches of 10 Southern Machinery product marketing shorts (9:16, zh + en, real footage, brand BGM, per-video English slogan CTA), delivered to Google Drive.

Files: `SKILL.md` (agent instructions) · `scripts/` (common, tts, cards, build, qc, catalog_sheets, setup, new_batch, upload_drive) · `templates/` (project.example.json, specs_template.py) · `references/` (method, input/output spec, footage catalog schema, QA, feedback log, versioning, changelog) · `examples/odd-form-insertion-batch4/`.

Requires: ffmpeg/ffprobe, python3 (numpy, pillow, edge-tts), static Noto Sans CJK SC font (setup.sh), gws CLI for Drive. Fonts for cards come from `../smt-product-video-rebrand/assets/fonts`.
