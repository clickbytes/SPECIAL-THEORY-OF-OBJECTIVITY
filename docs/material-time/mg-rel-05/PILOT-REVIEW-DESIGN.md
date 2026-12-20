# E1 result-blind pilot review implementation

Status: synthetic fixtures pass; no actual E1 outcomes were read to set or change any criterion. This review module is separate from scheduler/runtime hash inputs and does not launch jobs.

## Input schema

`pilot_review.authorize_e1(data_root, release_manifest, revision)` first validates the frozen release, then uses its `code_sha256` revision and calls `campaign.state(row, revision)` for every E1 row. It requires exactly 80 growth rows and 752 depth rows (832 total) from the release union. The adapter temporarily points the runner at the chosen data root while validating output manifests. It never reads a native output whose state is missing, pending, stale, corrupt, blocked, failed, or unverified. `collect_history` requires this state map and reads task outputs only when the corresponding growth and depth rows are COMPUTED.

For each fixed history ID 201–208, collection runs under `<data_root>/<Task.key>/`.

- Branch arms: `candidate`, `balanced`, `identity`, and exact `shuffle` matched to candidate for both roots 0 and 1.
- References: `pure_t` at root 0 and `pure_d` at root 1.
- Growth rows: `g6-growth.json` and `g7-growth.json`; required composition fields are `local.active_D_share`, `D_count`, and `total_substitutions`.
- Cheap F64 rows: `g6/g7-{base,10}.json`; read `bridges.F64`, retain snapshot and graph hashes, and keep each record status.
- G1: for every branch/root, run the unchanged `diagnostics.full_gate(task, pure_t=root0)` only when the gate's cheap rows and exact spectrum/projector cells are present. Required g4–g7 cheap base/10 rows, g6/g7 branch spectrum base/10/random, branch modes base/10, and pure-T spectrum/modes are checked first. Missing is `PENDING`, blocked input is `BLOCKED`, malformed or unverified input is `UNVERIFIED`; otherwise the existing gate returns PASS/FAIL/UNAVAILABLE.

No output is silently imputed. The exact-binomial denominator is eight histories per branch/root; every status other than PASS counts as a non-success and is reported by status. Continuous E1 contrasts are fixed in the module: g7 active and cumulative D root gaps for four branches; g7 base-minus-10 F64 reduction for each branch/root; candidate-minus-exact-shuffle F64 at base and 10% separately by root. The whole history is the resampling unit. Missing contrast values are counted, complete-case whole-history intervals use the simultaneous max-|t| bootstrap, sign-flip p-values feed one Holm family over all fixed continuous columns.

The power helper requires named fixed target effects, a named equivalence contrast, and an assumed G1 success probability. It takes SDs from pilot history contrasts, uses the frozen target/margin inputs supplied by the coordinator, and combines rejection, equivalence-containment, and exact-binomial success power while retaining the 32 confirmatory / 32 blind floors. It returns `POWER_UNAVAILABLE_INCOMPLETE_PILOT` with reasons until all eight histories have complete G1 statuses and all continuous contrast blocks. It must not be used to select or change scientific criteria.

## Synthetic validation

Focused tests cover the eight-history denominator, one pending G1 treated as failure in the exact bound, per-contrast missingness, whole-block bootstrap, Holm output, empty-root file collection, and the 32+32 power floor. No actual pilot data path is read by these tests.

```bash
python -m pytest -q docs/material-time/mg-rel-05/tests/test_pilot_review.py
```

Expected command interface after a drained checkpoint:

```bash
python docs/material-time/mg-rel-05/pilot_review.py \
  --data-root docs/material-time/mg-rel-05/data \
  --release-manifest docs/material-time/mg-rel-05/PILOT-RELEASE.json \
  --output docs/material-time/mg-rel-05/e1-pilot-review.json
```

Focused synthetic adapter tests include a physically present but PENDING row that remains unread, exact release-union coverage, and a COMPUTED state whose artifact manifest changed to STALE; the row remains unread. Numeric power stays unavailable for any synthetic pilot with missing blocks and computes only for a complete synthetic eight-history fixture. No actual pilot results were read. Focused test result: 5 passed. Module SHA-256 `8d842f0b5d6aafcb2ea08f5a72f68016345869431b3e82d1c815de0afa40d6db`; test SHA-256 `e9e1db20b76d1e120070ed4fc3b5962fe159cb5a75fa5ffe0eaca94b339de0d4`.

Next readiness check: wait for a drained E1 checkpoint, verify all 80 growth and 752 depth states, then run the review with the frozen pilot release manifest. No partial outcomes may be summarized.
