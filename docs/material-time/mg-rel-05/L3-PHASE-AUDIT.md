# L3 E4/E5 analysis checkpoint — 2026-12-20

## Implementation and validation

`phase_analysis.py` contains result-blind per-history summaries: centered order parameter `m=2x−1`, variance of history means, Binder cumulant with explicit zero-second-moment handling, paired root gaps, finite-size `y∞+c/N` fit with a held-out size, and relative curve RMSE for cross-grammar comparisons. Edge-level tag correlation is explicitly `BLOCKED`: runner growth JSON persists aggregate D counts and sequence hashes, but not the complete per-edge tag vector aligned to graph edges. No phase outcome was analyzed because there are no pilot outputs.

Commands:

- `pytest -q docs/material-time/mg-rel-05/tests/test_phase_analysis.py` — 4 passed; tests cover zero Binder denominator, paired root gap, blocked tag correlation, known `1/N` correction with held-out prediction, and supported/rejected curve controls.
- `python -m py_compile docs/material-time/mg-rel-05/phase_analysis.py` — passed.
- `campaign.make_plan()` plus `phase_analysis.audit_plan()` — ledger audit below; plan construction only, no jobs.

## Frozen ledger audit

The ledger has 10,640 unique rows overall. E4 contributes 8,000 growth tasks, which cover 125 grid cells × 8 histories × 2 roots × 4 kernels. The E4 rows request `metrics=cheap`, and that runner computes base and 10% perturbation snapshots with bridge F64; therefore the preregistered F64 disturbance signal is available in principle without adding E4 depth tasks. E4 task rows do not identify the F64 field by name, but the cheap runner's `bridges.F64` output is the source. Shared E1 rows may extend some E4 tasks through g7; the grid's E4-only tasks are g3–g6.

E5 has 1,280 probe rows (8 histories × 2 roots × 4 kernels × 5 sizes × 2 tags), but the encoded grammar set is `TD` and `B`, not the preregistered training set `A` and `B`. Grammar A is missing. Grammar C is absent, which is appropriate before the blind release, but the ledger itself has no explicit blind gate dependency or release marker. It also encodes neither the required synchronous-generation schedule nor the three initial graph contrasts. Thus the current E5 queue cannot support the registered full training transfer or schedule/initial-graph contrasts. The old queue is left unchanged.

## Versioned prerelease addendum proposal

Propose `MG5-E5-ADDENDUM-01` before any pilot release. Keep all existing task rows and hashes intact. Add a new task namespace with explicit grammar, schedule, initial graph, root, kernel, history, size, and tag dimensions and dependency gates.

- Training grammar A: 64 growth histories (8 × 2 × 4) and 640 probe records (64 × 5 sizes × 2 tags). This repairs the missing A training arm; keep existing B tasks.
- Blind grammar C: separately gated after sealed training predictions, 64 growth histories and 640 probes. Do not materialize/read outputs before L5/coordinator blind authorization.
- Schedule and initial graph contrasts: add explicit task fields and IDs. For the full 2-schedule × 3-initial-graph crossing, the current uniform/single-edge baseline is already present for B and TD only. Add the other five schedule/initial-graph combinations for each of A, B and C. This is 15 combinations × 64 histories/roots/kernels = 960 growth tasks and 15 × 64 × 5 sizes × 2 tags = 9,600 probes. Grammar A's baseline itself adds another 64 growth + 640 probes; C's baseline adds 64 + 640. Total proposed addendum: 1,088 growth and 10,880 probe records. Partitioned: A/B training 704 growth + 7,040 probes; C blind 384 growth + 3,840 probes. This counts distinct sequence-generation conditions and assumes one shared growth checkpoint chain per combo, with probes at five sizes and both tags. These are proposed counts, not present ledger coverage.

The addendum must define exact synchronous update order, delayed-decision semantics, initial graph edge/tag/root mappings, matched expansion windows, deterministic seed streams, and source/code hashes before task IDs are frozen. Avoid any choice informed by pilot results. No grammar C measurements occur under this proposal until blind release.

## Synthetic controls and limits

The known `1/N` correction synthetic curve is recovered at a held-out size. Analytic curve controls inside and outside the 10% normalized RMSE criterion are classified as expected. These check functions only; they are not MG5 evidence. Finite-size discrimination among transition, crossover, and analytic-memory models remains a planned analysis once records exist. No phase map, transition claim, grammar agreement conclusion, or H4 conclusion follows from this checkpoint.
