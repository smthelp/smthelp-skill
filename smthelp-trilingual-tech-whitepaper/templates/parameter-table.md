# Key Parameter Summary — Template

Use this table in Section 11. Keep the same rows across all three languages; only the wording of the `Status` column is translated.

| Parameter | Value / requirement | Source | Status |
|---|---|---|---|
| {{PARAM_1}} | {{VALUE}} | `[A#]` / `[I#]` | Confirmed / 待确认 / 未確定 |
| {{PARAM_2}} | {{VALUE}} | `[A#]` | Customer condition |
| {{PARAM_3}} | {{VALUE}} | `[A2][A3]` | Confirmed (match to customer drawing `to be confirmed`) |
| {{PARAM_N}} | {{VALUE}} | — | `to be confirmed` |

## Column rules

- **Parameter** — include unit in the name where useful (`Hole diameter (finished)`), not in every value cell.
- **Value / requirement** — if multiple sources disagree, list all with their tags; do not pick one silently.
- **Source** — tag only; do not write file paths in the table. The full index is Section 12.
- **Status** — one of: `Confirmed`, `Customer condition`, `Competitor reference — not an SM commitment`, `Derived — to be confirmed`, `to be confirmed`.

## Common rows for jumper-wire / THT insertion guidelines

| Parameter | Typical source |
|---|---|
| Wire diameter range | Product catalog / manual |
| Customer wire diameter | Customer technical note |
| Span range | Product catalog |
| Customer hole pitch | Customer drawing / technical note |
| Formed lead length | Product catalog / manual |
| Hole diameter | Customer + IPC-2222 floor + competitor reference |
| Pad diameter | IPC formula + customer drawing |
| Board thickness | Customer condition |
| Lead protrusion below board | Derived — flag, not commitment |
| IPC Table 7-3 max protrusion | IPC (verbatim in attachment) |
| Cycle rate | Product catalog |
| Mold change time | Product catalog |
| Dimensions / power / air / slots | Product catalog / manual |
| Stencil area ratio / aspect ratio | IPC-7525 (verify original) |
| Stencil aperture / thickness | `to be confirmed` |
| Clinch angle | `to be confirmed` (competitor value only for reference) |
| On-machine compatibility | Customer note + public video cases |
