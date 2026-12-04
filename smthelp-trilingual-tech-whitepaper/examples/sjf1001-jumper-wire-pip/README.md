# Worked Example — SJF1001 Jumper Wire / Pin-in-Paste

Source: HOKS customer job, 2026-12-04. This example contains **no customer-proprietary drawings** — only the structural artifacts that make the method reproducible.

## Job input

| Item | Value |
|---|---|
| Product | SJF1001 Jumper Wire Feeder |
| Process | Pin-in-Paste (customer wrote "Pin in Place (PIP)") |
| Customer conditions | φ0.6 mm tinned copper wire; φ1.0 mm hole; 15 mm span; 1.6 mm board; target CM402 + DT401 |
| Attachments | 8 files: technical note (CN PDF), catalog V03, manual, landing HTML, 2 competitor datasheets, deep-research PDF, notebook MD |
| Languages | CN / EN / JP |
| Output | 3 Markdown + 3 per-language HTML + 1 combined HTML |

## Source hierarchy actually used

| Tag | Nature | Weight |
|---|---|---|
| `[A1]` | Customer technical note, 2026-12-03, quotes IPC-A-610E clauses verbatim | primary fact |
| `[A2]` | Product catalog V03 — wire φ0.5–1.2 mm, span 6–40 mm, lead 3–5 mm | product envelope |
| `[A3]` | Equipment manual — modules, control, `3 ≤ b (= c + d + 0.2) ≥ 5` | mechanism/params |
| `[A4]` | Landing HTML — model `SM-JWF-01` (conflicts with A1/A2) | medium |
| `[A5][A6]` | Universal JW88/JW8 datasheets | **competitor reference only** |
| `[A7]` | Deep-research PDF | industry context |
| `[A8]` | Notebook MD — custom nozzle capability | medium, no engineering params |
| `[S1]` | `smthelp-brand-voice` | hard rules |
| `[S2]` | `southern-machinery-customized-feeder-sales` | solution logic |
| `[S3]` | `smt-tht-industry-whitepaper` | structure reference |
| `[I1]` | IPC-A-610E-2010 §1.3/1.5.5/1.5.9/7.3.1/7.3.3 表7-3/7.3.5 表7-4/7.5.4.1 | strong (verbatim in A1) |
| `[I2]` | IPC-2222/2221 hole & pad formulas | verify original |
| `[I3]` | IPC-7525 area ratio ≥0.66 / aspect ratio ≥1.5 | verify original |

## Ground truths (sample)

- `F-01` SJF1001 de-reels → straightens → feeds → cuts → forms → delivers, no scrap. `[A3]`
- `F-07` φ0.6 wire in φ1.0 hole: diametral clearance 0.4 mm, single-side 0.2 mm; supplier judges insertable. `[A1]`
- `F-10` **No implementation case with reflow as the premise; post-reflow results require sample evaluation.** `[A1]`
- `F-13` IPC Table 7-3 max protrusion: Class 1 no short / Class 2 2.5 mm / Class 3 1.5 mm. `[I1]`

## Adversarial findings (sample of 12)

| ID | Risk | Evidence | Action |
|---|---|---|---|
| R-01 | Model conflict SJF1001 / SM-JWF-01 / JUMPER WIRE FEEDER | `[A1][A2][A3][A4]` | confirm with sales |
| R-02 | "Pin in Place" vs IPC `pin-in-paste = intrusive solder` | `[A1][I1]` | ask customer |
| R-03 | No direct CM402+DT401 case; Panasonic NPM case is feeder-only | `[A1][A8]` | on-site validation, no written commitment |
| R-04 | No reflow implementation case | `[A1]` | sample evaluation mandatory |
| R-05 | 3–5 mm lead on 1.6 mm board → 1.4–3.4 mm protrusion vs Class 2/3 max | `[A2][A3][I1]` | first-article measurement |
| R-06 | No stencil aperture figures | `[I1][I3]` | sample DOE, do not pre-fill |
| R-07 | Retention not quantified (paste tack + 0.2 mm clearance) | `[A1]` | vibration/drop validation |
| R-08 | Hole tolerance missing | `[A1][A2][A3]` | confirm from drawing and drilling capability |
| R-09 | Manual lead formula variables c/d undefined | `[A3]` | ask engineering for definition |
| R-10 | Pad size not given | `[A1][I2]` | confirm from customer drawing |
| R-11 | Competitor data misattribution risk | `[A5][A6]` | tag as competitor reference |
| R-12 | IPC version: attachment quotes A-610E-2010 | `[A1][A7]` | confirm applicable version |

## Delivered structure

Each language: 12 numbered sections + 19 tables + 13 `##` headings. Combined edition: cover + 3 chapters + footer, forced page break before each language.

## Reproduction

```bash
python3 scripts/extract_attachments.py --src <customer dir> --out <out>/_extract
# agent composes three Markdown drafts from templates/guideline-outline.md
python3 scripts/verify_consistency.py --dir <out> --prefix SJF1001_PIP_Design_Guideline
python3 scripts/render_html.py --dir <out> --prefix SJF1001_PIP_Design_Guideline --lang all --combined
```
