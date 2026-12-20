# E4-R01 method decision, 2026-12-20

Adopt the [paired refinement convention](E4-R01-PROPOSAL.md) for future
analysis of the released family 50 training design. No refinement points
have been selected. This clarification was made from design metadata and
synthetic examples before inspecting any E4 grid scores. It changes no
worker output or release eligibility.

For each of the two ranked edges, [design](e4_refinement.py) includes both
endpoints, their midpoint and all four axis-aligned offsets of five
percentage points about each of those three locations, discarding points
outside the closed square. Deduplicate and include the seven protocol
controls. Pass integer basis points to the confirmation draft, subject to
a separate hash freeze of the full ranked table, input coverage and power
decision. The caller must validate state and artifact hashes before
adaptation. Missing arms block selection. No extrapolation or imputation.

An [independent array check](tests/test_e4_refinement.py) used the actual
ledger conditions and substituted random fields for all observations.
All 220 scores agreed with vectorized first differences and medians to
within 1e-12 after shuffling the input. The combined points reproduced
the confirmation draft's fixed-control union. Reproduce in this directory
with the command below. Retain all historical off-grid cells for reporting.

```bash
python -m pytest -q tests/test_e4_refinement.py tests/test_e4_paired_edges.py tests/test_e4_preflight_839.py
```
