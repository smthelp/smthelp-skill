# CHANGELOG · smthelp-trilingual-tech-whitepaper

> Double-layer versioning:
> - `VERSION` / `SKILL.md metadata.version` — process version, bumped only when workflow, rules, or script interface changes.
> - `config/*.json config_version` — bumped when languages, brand colors, source tags, or IPC profiles change.
>
> Principle: **config changes must not require SKILL.md logic edits.**

---

## [1.0.0] — 2026-12-04

### 新增
- Initial release, generalized from the HOKS SJF1001 jumper-wire Pin-in-Paste design-guideline job (2026-12-04).
- SKILL.md: 11 sections covering division of labour, inputs/outputs, invocation, version management, config & template extension points, upgrade workflow, quality gate, known pitfalls.
- Explicit boundary vs `smt-tht-industry-whitepaper`: engineering design guideline (this skill) vs marketing Lead Magnet outline (that skill). No merge, no rename.
- Evidence contract: every figure tagged `[A#]` / `[S#]` / `[I#]`; unsupported items marked `待确认` / `to be confirmed` / `未確定` in all three languages.
- Adversarial-review step: ground truths `F-…` → derivation → red-team → risk register `R-…` → corrected conclusion.
- Config: `defaults.json`, `languages.json`, `source-tags.json`, `ipc-profiles.json`.
- Templates: `guideline-outline.md`, `parameter-table.md`, `footer-snippet.md`, `html-print.css`.
- Scripts: `extract_attachments.py`, `render_html.py`, `verify_consistency.py`, `selfcheck.py`, `build_whitepaper.py`.
- References: source hierarchy, extraction playbook (incl. Chinese-filename encoding pitfall), HTML print spec, adversarial-review checklist.
- Example: `examples/sjf1001-jumper-wire-pip/` — worked source hierarchy and risk register from the real job.
- Print output: Southern Machinery brand colors (`#90C641` / `#0AA5A5`), `@page A4`, repeating table headers, per-language and single combined edition; user prints to PDF via browser (no direct PDF generation in this release).

### 验证
- Derived from an actual delivered job: 3 languages, 19 tables / 13 sections per language, 60/57/61 `待确认` markers, 12 risk items `R-01…R-12`.
- Combined edition verified: 3 chapters, 58 tables, 39 headings, forced page-break before each language.
- `scripts/selfcheck.py` and `scripts/verify_consistency.py` run against the bundled example.

### 边界
- PDF file generation is unsupported in this WorkBuddy release — HTML print-ready output only.
- Cloud-doc authority (if designated) is stored per project in `config/project-overrides.json`; local files then become archive copies.
