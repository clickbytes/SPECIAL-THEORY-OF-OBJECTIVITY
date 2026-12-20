# E2 identity-root partial readout specification

**Date:** 2026-12-20
**Status:** Analysis-only and nonconfirmatory. Synthetic rows only so far; awaiting a separately supplied drained readout bundle. No campaign outputs were read or modified.

## Purpose and command

[`e2_identity_partial_readout.py`](e2_identity_partial_readout.py) reads an explicit JSON bundle with schema `mgrel05.e2-e3-readout`. It does not scan campaign paths or access state/artifact files. It expects `tasks` with `id`, `task`, `kind`, `experiments`, and `scheduler_status`, plus `rows` with `task_id`, `generation`, `status`, `active_D_share`, `n`, and `M` for computed observations. Optional `identity_expected` and `identity_recorded` are checked against the independently recomputed exact expectation.

```bash
python docs/material-time/mg-rel-05/e2_identity_partial_readout.py \
  drained-e2-e3-readout.json e2-identity-partial-readout.json
```

The output contains all fixed E2 identity/uniform-edge cells for eight gate pairs, roots 0/1, generations 3–7, and histories 201–208: 80 condition/root/generation groups with eight history slots each. It emits `NOT_A_CONFIRMATORY_VERDICT` unconditionally. Each group with at least two computed histories also gets a 10,000-draw marginal percentile interval from resampling complete history residuals; incomplete groups use available computed histories only and report their exact count. These intervals are descriptive and not familywise-adjusted.

## Estimand and validation

For each fixed condition and root, expected share is the exact finite-event identity-kernel expectation from `identity_root_memory.identity_share`, with `q`, `a`, and `b` converted from frozen percentages. For the single-edge seed, generation `g` has `t=(6^g−1)/5` events, `n=2+4t`, and `M=1+5t`. Computed observation residual is `active_D_share − expected_share`.

Rows are read only if their task has `scheduler_status=COMPUTED` and the row itself has status `COMPUTED`; partial files for pending tasks are excluded. The code checks the exact expected `n/M`, preserves missing task/row/state/status and invalid-size counts, and optionally rejects any input bundle with failed release-ledger hash checks. Missing rows remain in the denominator of eight and never count as observations.

The identity null is an expectation for the topology-free identity kernel, not a phase model or candidate-kernel prediction. Reported per-history residuals and group averages are descriptive. No success, equivalence, or confirmatory verdict is generated.

## Synthetic validation

Tests are in [`tests/test_e2_identity_partial_readout.py`](tests/test_e2_identity_partial_readout.py):

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_e2_identity_partial_readout.py
```

Result: **5 passed**. Synthetic controls cover all 80 groups, finite event-count predictions across asymmetries and roots, explicit 8-history missing denominators, exclusion of a computed-looking row whose task state is pending, exact generation-size checks, release-hash mismatch rejection, and bundle input hashing.

## Drained checkpoint readout

The supplied frozen bundle [`partial-checkpoint-466.json`](e2-e3-readout/partial-checkpoint-466.json), SHA-256 `c9acd3656d4b2a163bc7ed455c10be4bf8e15c6fd0572e7d32a1267805eb6125`, was analyzed after hash verification. The E2 output is [`e2-identity-partial-checkpoint-466.json`](e2-e3-readout/e2-identity-partial-checkpoint-466.json), SHA-256 `84bf19fbdb1aaa558a9c72fffa5cf366bf33c6d1307990fc4890e84856370972`. It retains 80 groups and 640 history slots: 268 computed, 325 pending and 47 explicitly not planned. All 268 supplied/recomputed expected-share checks match. Sixty-six groups have at least two computed histories and receive the marginal 10,000-draw residual interval; 14 do not. This is partial descriptive coverage and has no confirmatory verdict.

## Limitations

This readout is intentionally limited to E2 family-50 identity/uniform-edge tasks on the single-edge seed. It does not analyze candidate/balanced/shuffle kernels, topology-dependent drift, E3, other schedules or initial graphs, or missing histories outside the fixed IDs. It does not verify a bundle’s artifacts itself; the incoming `e2_e3_readout.py` bundle is expected to perform state/release/artifact validation and include its checks. The module performs additional task-state and size consistency gates but cannot recover absent source rows.

No live bundle has been read yet. After delivery, the exact bundle hash, all 80 denominator/status summaries, and actual expected-versus-observed residuals will be recorded in a separate result report without a confirmatory verdict.

## Hashes

SHA-256:

| File | SHA-256 |
| --- | --- |
| `e2_identity_partial_readout.py` | `afebfa0c03f8c37125044373d3c8557420e09c85f07efecb194c943739000d54` |
| `tests/test_e2_identity_partial_readout.py` | `547e00b897e29db76142a50d373d459ecc98ac6197dfc61010dcf9c08c76d399` |

**Next step:** analyze only the drained, hash-checked bundle supplied by the coordinator, retain all eight history slots per group, and report pending/blocked/missing states separately from computed residuals.
