---
name: smthelp-trilingual-tech-whitepaper
description: "Generate a trilingual (Chinese / English / Japanese) technical design-guideline white paper for Southern Machinery SMT/THT equipment, grounded strictly in customer attachments + local repo skills + IPC standards. Every figure carries a source tag; unsupported items are marked 待确认. Use for requests like 三语白皮书 / 设计指引 / 技术白皮书 / trilingual white paper / design guideline / PIP 工艺指引 / product design guide. Outputs Markdown (one per language) plus A4 print-ready branded HTML (per-language and combined edition). NOT for marketing Lead Magnet outlines (use smt-tht-industry-whitepaper)."
metadata:
  version: 1.0.0
  source: hermes
  origin: "sales-engineering/trilingual-tech-whitepaper"
  related:
    - smt-tht-industry-whitepaper
    - smthelp-brand-voice
    - southern-machinery-customized-feeder-sales
---

# Trilingual Technical Whitepaper / Design Guideline

Generate evidence-anchored, brand-consistent technical design guidelines in **Chinese, English and Japanese** from customer attachments, Southern Machinery repo skills, and IPC standards.

## 0. Division of labour — READ FIRST

| Skill | Purpose | Output | Do NOT use for |
|---|---|---|---|
| **This skill** | Evidence-anchored **engineering** design guideline / whitepaper, tri-language, with source tags + risk register | CN/EN/JP Markdown + print-ready HTML | Marketing lead magnets |
| `smt-tht-industry-whitepaper` | Generic **marketing** industry white-paper **outline** (Lead Magnet, gated content) | English outline only | Customer-specific technical guidelines |
| `smthelp-brand-voice` | Brand voice hard constraints (terminology, banned words, CTA) | Rules, not documents | — (this skill loads it) |
| `smthelp-knowledge-base` | Verified product specs | Spec lookups | Whitepaper composition |

Trigger: user supplies customer attachments (PDF / PPTX / PPT / HTML / MD) and asks for a **design guideline / technical whitepaper** in two or more languages, especially with IPC or DFM content.

**Do not merge into or rename** `smt-tht-industry-whitepaper`. Both skills coexist; this one is the engineering track.

## 1. When to invoke

Any one of:
- "三语白皮书" / "设计指引" / "技术白皮书" / "日文版白皮书"
- "trilingual white paper" / "design guideline" / "engineering guide"
- Customer asks for DFM rules, hole/pad tolerances, lead length, stencil aperture, feeder/nozzle design grounded in their PCB data
- Request explicitly wants source citations and `待确认` markers rather than invented values

## 2. Hard rules (non-negotiable)

1. **Evidence first.** Every number, clause, and conclusion must carry a source tag: `[A#]` attachments, `[S#]` skills, `[I#]` IPC. See `references/source-hierarchy.md`.
2. **Never invent.** Model, capacity, dimension, tolerance, certification, price, lead time, yield, ROI, cycle time, customer reference — if not in a verified source, write `待确认` / `to be confirmed` / `未確定`. This extends repo-root `AGENTS.md`.
3. **Competitor data is comparison-only.** Universal / Japanese / other vendor figures must be tagged `competitor reference — not an SM commitment`. Never present them as Southern Machinery specs.
4. **No direct PDF generation in this release.** Produce Markdown + A4 print-ready branded HTML; the user prints to PDF via browser. Do not attempt browser-print automation, pip converters, or other PDF writers.
5. **Three languages must be consistent.** Same source tags, same risk IDs, same numbers. Only prose differs. Run `scripts/verify_consistency.py`.
6. **Cloud doc is authority after publication.** When the user designates a cloud node as the source of truth, record it in `config/project-overrides.json` and route subsequent edits there; local files become archive copies.
7. **Brand voice** from `smthelp-brand-voice`: keep SMT/THT/PCB/CPH/Feeder/Nozzle/Reflow/Wave Soldering in English; drop empty adjectives; end with the two mandated CTA lines (see `templates/footer-snippet.md`).

## 3. Inputs

| Input | Required | Notes |
|---|---|---|
| Customer attachment set | Yes | PDF / PPTX / PPT / HTML / MD, any mix. Paths may contain Chinese characters — see `references/extraction-playbook.md` §Encoding |
| Target product / process | Yes | e.g. SJF1001 jumper wire + Pin-in-Paste |
| Languages | Default CN/EN/JP | Configurable in `config/languages.json` |
| IPC baseline | Recommended | e.g. IPC-A-610E-2010; version must be stated, not assumed |
| Cloud node override | Optional | `space/d/{id}` link; makes that doc authoritative for later edits |
| Output directory | Optional | Defaults to the attachment directory |

## 4. Outputs

Per run, in the output directory:

| File | Purpose |
|---|---|
| `{slug}_CN_v{VERSION}.md` | Chinese source-of-truth draft |
| `{slug}_EN_v{VERSION}.md` | English source-of-truth draft |
| `{slug}_JP_v{VERSION}.md` | Japanese source-of-truth draft |
| `{slug}_CN_v{VERSION}.html` | A4 print-ready, branded (optional, `--html`) |
| `{slug}_EN_v{VERSION}.html` | ditto |
| `{slug}_JP_v{VERSION}.html` | ditto |
| `{slug}_Trilingual_v{VERSION}.html` | Single combined edition, one print → one PDF (optional, `--combined`) |
| `CHANGELOG.md` | Run-level change record in the output directory |

All HTML uses Primary Green `#90C641` / Primary Teal `#0AA5A5`, `@page A4`, repeating table headers, row-level page-break avoidance, and a masthead + footer. See `references/html-print-spec.md`.

## 5. Invocation

### 5.1 Standard run

```bash
python3 scripts/build_whitepaper.py \
  --config config/defaults.json \
  --project /abs/path/to/project-overrides.json \
  --out /abs/output/dir \
  --html --combined
```

If `--project` is omitted, the agent still follows the workflow manually and uses `templates/` to compose the Markdown; the script only automates deterministic parts (scaffolding, HTML conversion, consistency check, changelog).

### 5.2 Agent workflow (always, even with script)

1. `scripts/extract_attachments.py` — extract text from PDF/PPTX/HTML/MD into `_extract/`.
2. Build the source hierarchy table `[A#]` from actual files; never guess titles from filenames.
3. **First-principles decomposition** — list ground truths `F-01…` with sources.
4. **Derivation** — process flow, layout rules, hole/pad, lead, stencil, feeder/nozzle.
5. **Adversarial review** — attack each conclusion; produce risk register `R-01…`.
6. **Corrected conclusion** — demote anything unclosed to `待确认`.
7. Compose CN → EN → JP from `templates/guideline-outline.md`, keeping risk IDs and source tags identical.
8. Run `scripts/verify_consistency.py` (tag parity, risk parity, number parity, banned-word scan).
9. Generate HTML with `scripts/render_html.py --lang all --combined`.
10. Write `CHANGELOG.md` in the output directory.

### 5.3 Updating an existing run

- Local files still authoritative → edit the Markdown, re-run steps 8–10, bump patch version.
- Cloud doc designated authoritative → call `node-info`, `get_doc_reviews.py`, then the matching library doc edit path. Never overwrite blindly. Record the node in `config/project-overrides.json`.

## 6. Version management

Double-layer versioning, same principle as `foreign-trade-geo-audit`:

| Layer | File | Bump when |
|---|---|---|
| Process version | `VERSION` + `SKILL.md` `metadata.version` | Workflow, rules, or script interface changes |
| Config version | `config/*.json` `config_version` | New language, changed colors, new source-tag scheme |
| Document version | Output `{slug}_*_v{X.Y.Z}.md` | Content added/changed in a project |

Rules:
- Semantic: MAJOR = incompatible structure; MINOR = new optional capability; PATCH = fix/clarification.
- Every bump must add a `CHANGELOG.md` entry with date, version, and what changed.
- Config changes must **not** require editing `SKILL.md` logic — read from config at runtime.
- Before bumping, check `git -C <repo> log -1` and rebase onto `origin/main`.

## 7. Configuration & template extension points

| File | Extend by |
|---|---|
| `config/defaults.json` | Add languages, change brand colors, adjust output filename pattern, toggle `--html`/`--combined` defaults |
| `config/source-tags.json` | Add new source-tag prefixes or citation weights |
| `config/languages.json` | Add a language (requires a matching `templates/guideline-outline.{lang}.md`) |
| `config/ipc-profiles.json` | Add IPC standard versions and clause maps |
| `templates/guideline-outline.md` | Change section order/titles; keep placeholders `{{...}}` intact |
| `templates/parameter-table.md` | Change the key-parameter summary table shape |
| `templates/footer-snippet.md` | Change branding footer / CTA (must keep mandated CTA lines for customer-facing output) |
| `templates/html-print.css` | Change print layout; brand colors come from config |

To add a language: copy `templates/guideline-outline.md` → `guideline-outline.{code}.md`, add the code to `config/languages.json`, bump config version, run the verifier.

## 8. Upgrade workflow (for maintainers)

1. **Fetch first** — the shared repo is updated from multiple machines. `git -C F:/smthelp-skill-repo fetch origin main` (run in background; foreground fetch is killed here), then rebase.
2. Create a branch or work directly on `main` with non-destructive increments only. **Never force-push or wholesale-overwrite.**
3. Add files / edit config. Do not rename or merge this skill into another.
4. Run `python3 scripts/selfcheck.py` — validates SKILL.md frontmatter, VERSION parity, all referenced files exist, no banned words in SKILL.md.
5. Run the verifier against the bundled example: `python3 scripts/verify_consistency.py --examples`.
6. Update `CHANGELOG.md` and `VERSION`.
7. Commit with a scoped message: `smthelp-trilingual-tech-whitepaper vX.Y.Z: <what changed>`.
8. Push with the one-shot token URL (see repo memory); update local `origin/main` tracking ref.
9. If the skill is needed in the active WorkBuddy session, ensure the `~/.workbuddy/skills/` junction points at this directory and restart WorkBuddy.

## 9. Quality gate before delivery

- [ ] Every figure has a source tag.
- [ ] Every unsupported item says `待确认` in all three languages.
- [ ] Competitor numbers carry the non-commitment tag.
- [ ] Risk IDs `R-…` are identical across languages.
- [ ] `scripts/verify_consistency.py` passes.
- [ ] HTML has `@page A4`, brand colors, no external network requests.
- [ ] Cloud authority recorded if user designated one.

## 10. Known pitfalls (from the SJF1001 build)

- **Chinese filenames break under Git Bash** — the CLI receives `????`. Copy to an ASCII short name first, or use PowerShell `Copy-Item -LiteralPath`.
- **Model conflict** — catalog says `SJF1001`, landing HTML says `SM-JWF-01`, manual says `JUMPER WIRE FEEDER`. Record as a risk; do not pick one silently.
- **Acronym ambiguity** — customer wrote "Pin in Place (PIP)"; IPC defines `pin-in-paste = intrusive solder`. Ask; do not assume.
- **Math that looks like a spec** — deriving lead protrusion from lead length minus board thickness is a risk flag, not a commitment, when the manual's variables are undefined.
- **IPC formulas from public compilations** — IPC-2222/2221 hole & pad formulas and IPC-7525 area/aspect ratio are second-hand; tag `verify against original`.

## 11. Related files

- `references/source-hierarchy.md` — source-tag scheme and citation weights
- `references/extraction-playbook.md` — PDF/PPTX/HTML extraction, encoding pitfalls
- `references/html-print-spec.md` — branded A4 print layout contract
- `references/adversarial-review.md` — red-team checklist for engineering guidelines
- `templates/guideline-outline.md` — canonical section structure
- `templates/parameter-table.md` — key-parameter summary template
- `templates/footer-snippet.md` — branding footer + mandated CTA
- `templates/html-print.css` — reusable print stylesheet
- `scripts/build_whitepaper.py` — orchestrator (scaffold + pipeline)
- `scripts/extract_attachments.py` — multi-format text extraction
- `scripts/render_html.py` — per-language + combined HTML renderer
- `scripts/verify_consistency.py` — cross-language parity + banned-word scan
- `scripts/selfcheck.py` — skill structure validator
- `examples/sjf1001-jumper-wire-pip/` — worked example (source hierarchy, risk register, section map)
