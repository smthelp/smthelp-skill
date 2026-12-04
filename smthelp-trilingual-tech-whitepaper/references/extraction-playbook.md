# Attachment Extraction Playbook

## Format → tool

| Format | Tool | Command pattern |
|---|---|---|
| PDF | `workbuddy-pdf` CLI, `-f md-plain` | `sh "<skill_dir>/scripts/run.sh" input.pdf out.md -f md-plain -q` |
| PPTX / PPT | `workbuddy-office-routing` → `workbuddy-pptx` | Follow that skill's material parsing |
| HTML | direct read | Extract body text; ignore CSS/JS, keep spec tables |
| MD | direct read | Already source-ready |

Do not use a generic PDF library instead of `workbuddy-pdf` when that skill is available.

## PDF extraction specifics

- Use one output directory per PDF: `workdir=$(mktemp -d ...)`; write to an explicit path, not stdout.
- `md-plain` gives recognised text and tables without layout noise; good for specs and clause quotes.
- For scanned pages or image-only tables, `-f png --dpi 150` and inspect the page image. Note that this release's PDF component has **no bundled OCR**.
- Check the log and byte count after extraction. A zero-byte result is a failure, not an empty page.
- Images are omitted unless `--image-dir` is passed; pass it only when visual confirmation is needed.

## Encoding pitfall (verified on Windows)

Chinese filenames are corrupted by Git Bash before reaching the CLI:

```
workbuddy-pdf: no such file: 'F:/.../HOKS-SJF1001-????-???-??-20261203-????.pdf'
```

Fix, in order of preference:

1. PowerShell: `Copy-Item -LiteralPath '<chinese path>' -Destination '<ascii path>'`, then run the CLI on the ASCII copy.
2. Bash: copy the file via a wildcard or a Python `Path` object, then use the ASCII name.
3. Do **not** pass the Chinese literal through `sh` / `python3 -c` inline commands.

In Python scripts, always write output paths as Windows absolute paths (`F:/...`), never `/tmp/...`.

## What to extract for a design guideline

| Section | Look for in attachments |
|---|---|
| Source hierarchy | File titles, dates, version labels, document numbers |
| Product envelope | Model, dimensions, power, wire diameter, span, lead length, cycle rate, mold change |
| Mechanism | Module names, sensor types, control method, signal interface |
| Customer conditions | Hole diameter, board thickness, span, material, target machine, intended process |
| IPC clauses | Section numbers and table values quoted verbatim |
| Competitor reference | Hole/pad recommendations, clinch angles, accuracy — tag as competitor only |
| Gaps | Anything asked by the customer that the attachments do not answer → `待确认` |

## Cross-check before writing

- Does the spec table header match the unit? (e.g. `≤1.5S/piece` vs `≤1.5 s/piece`)
- Are there two model numbers for the same product? → risk item, do not silently pick one.
- Does a manual formula contain undefined variables? → risk item, derivation becomes a flag not a commitment.
- Is the IPC version current? → state the version actually quoted; do not upgrade silently.
