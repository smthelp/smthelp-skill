# Adversarial Review Checklist for Engineering Guidelines

Apply after derivation, before writing conclusions. Every finding becomes an `R-##` risk item in all three languages.

## Four-step pipeline

1. **Decompose to ground truths** — list `F-01…` with sources; no interpretation.
2. **Derive** — build process flow, layout rules, hole/pad/lead/stencil/feeder recommendations from those facts. Flag every assumption inline.
3. **Red-team** — attack each derivation with the checklist below.
4. **Correct** — demote anything unclosed to `待确认`; write a final conclusion bounded by what is actually verified.

## Attack angles

### A. Evidence provenance
- Is the number from an attachment, a skill, an IPC clause, or a guess?
- Is a competitor's figure being presented as ours?
- Is an IPC clause quoted verbatim or paraphrased from a public compilation?
- Does a model number differ across attachments? (SJF1001 / SM-JWF-01 / JUMPER WIRE FEEDER)

### B. Terminology
- Does the customer's acronym match the standard definition? ("Pin in Place" vs `pin-in-paste = intrusive solder`)
- Is a process route assumed where two exist (insertion-stage vs reflow-stage)?

### C. Physical / geometric conflicts
- Do derived dimensions exceed standard limits? Example: formed lead 3–5 mm on 1.6 mm board → protrusion 1.4–3.4 mm vs IPC 7-3 Class 2 ≤2.5 mm / Class 3 ≤1.5 mm.
- Is a formula based on undefined variables? (`3 ≤ b (= c + d + 0.2) ≥ 5` with c/d undefined)
- Is a "can be inserted" claim based on clearance math only, without process validation?
- Is a retention claim ("will not fall off") made in one process context but applied to another?

### D. Process gaps
- Does the supplier have an implementation case for the exact process route? If not, say so and require sample evaluation.
- Does a claimed compatibility have an on-machine case for the exact host model? (CM402+DT401 vs Panasonic NPM-series feeder case)
- Is stencil solder-volume compensation addressed, or only generic area/aspect ratio?

### E. Temporal / version risk
- Which IPC revision is quoted? Is a newer one applicable?
- Are attachment dates consistent with the claimed current spec?

## Risk-register template

| ID | Risk / item to confirm | Impact | Evidence | Recommended action |
|---|---|---|---|---|
| R-01 | … | … | `[A#]` / `[I#]` | … |

Rules:
- IDs must be identical across CN/EN/JP.
- Impact must be stated in operational terms (acceptance failure, bridging, dislodgement), not vague "quality risk".
- Evidence must cite tags; no silent claims.
- "Recommended action" must be concrete: confirm drawing, run sample DOE, on-site validation.

## Final-conclusion pattern

> Until R-01…R-nn are closed, this guideline serves only as DFM discussion input and sample-evaluation basis. It must not be used as a specification commitment, pricing basis, or yield guarantee. The supplier's commit-able scope is limited to the capabilities explicitly listed in `[A#]`; everything else requires sample validation.

Write the equivalent sentence in all three languages.
