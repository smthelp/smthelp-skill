# Source Hierarchy and Citation Rules

Every figure, standard clause, and conclusion in a generated guideline must carry a tag from this scheme.

## Tag classes

| Tag | Meaning | Weight | Rule |
|---|---|---|---|
| `[A1]`…`[An]` | Customer attachment | Primary fact | Resolve the real title from file content. Never guess from filename. |
| `[S1]`…`[Sn]` | Local repo skill | Strong rule | Cite `SKILL.md` filename, e.g. `smthelp-brand-voice`. |
| `[I1]`…`[In]` | IPC / industry standard | Strong **if quoted in an attachment** | Second-hand public compilations must say `verify against original`. |
| `[F-01]`… | Ground truth (derived) | Analytical | Must point back to an `[A]`/`[S]`/`[I]` tag. |
| `[R-01]`… | Risk register item | Blocking | Must be closed before any external commitment. |

## Building the hierarchy

1. Enumerate attachments; extract text first (`references/extraction-playbook.md`).
2. Read each file's own title header; assign `[A#]` in a stable order.
3. Record nature and citation weight in a table at the start of the guideline (Section 0.1 in `templates/guideline-outline.md`).
4. Load relevant skills: always `smthelp-brand-voice`; plus domain skills as applicable.
5. Record IPC clauses with exact section numbers and version year. If the standard version is not stated by the customer, write `IPC version to be confirmed`.

## Citation precedence on conflict

Follow IPC-A-610E §1.3 as quoted in the HOKS attachment:

1. Documented purchase requirements agreed by both parties
2. Master drawing reflecting customer detail
3. IPC-A-610 invoked by customer or contract
4. Other referenced documents — precedence set in the purchase order

**Practical consequence**: final lead length, pad size, and hole tolerance come from the customer drawing, not from a generic IPC formula.

## Unsupported values

If a value is absent from all sources, write the marker in each language:

| Language | Marker |
|---|---|
| CN | 待确认 |
| EN | to be confirmed |
| JP | 未確定 |

Never replace a gap with an estimate, an industry average, a competitor value, or a value inferred from a filename.

## Competitor data

Universal Instruments JW 88 / JW 8 datasheets and similar vendor material are attachments but are **competitor references only**:

- Tag: `[A#] (competitor reference — not an SM commitment)`
- Allowed: hole-span design comparison, clearance concepts, process context
- Forbidden: presenting the numbers as Southern Machinery capability or commitment

## Cloud authority override

If the user says "subsequent changes go to this cloud link":

1. Run `node-info` on the `/space/d/{id}` link to confirm kind and title.
2. Store the node id, title, and space in `config/project-overrides.json` (per project).
3. Later edits read the cloud doc fresh before writing. Local Markdown/HTML become archive copies.
4. If multiple language docs exist in the cloud, record one entry per language; never assume.
