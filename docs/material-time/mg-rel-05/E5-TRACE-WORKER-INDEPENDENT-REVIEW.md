# E5 trace worker independent review

**Scope.** Result-blind source/test review of `e5_trace_manifest_worker.py`, its focused test file, implementation note, and current proposal. I ran only the explicitly synthetic focused suite. No family50 manifest, graph, task output, or result was read, and no real trace job was run.

## Verified behavior

Command:

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_e5_trace_manifest_worker.py
```

Result: **15 passed**. The checks cover rejection of grammar C and non-core synthetic strata, manifest and source corruption, output checksum corruption, atomic replacement failure, deterministic stream hashes, nested first-32 prefix equality, and exact small-cycle/irregular-star return references within finite probe error.

The estimator identities are implemented correctly for the stated undirected normalized-adjacency setting: `zᵀSᵗz/N` estimates `tr(Sᵗ)/N`, and `zᵀdiag(pi)Sᵗz` estimates `tr(diag(pi)Sᵗ)` with `pi=d/(2M)`. Probe rows are retained over every time, so bootstrap resampling uses whole probe trajectories. The same row indices are used for both return measures and for the paired slope difference. The 32-probe sensitivity is the byte-identical first 32 vectors of the 128-probe stream. Seed words are SHA-256-derived with distinct probe/bootstrap domain labels and a row key; the ordered stream and prefix hashes are emitted.

Atomic file replacement and retry behavior are useful: `run_row` rechecks the synthetic descriptor and graph, refuses a mismatched existing output, and returns `ALREADY_COMPLETE` only when row/manifest/source/code provenance and payload checksum agree. `run_manifest` also checks the pinned numerical environment.

## Freeze blockers for any real-data adapter

1. **The mask is not the fixed mask contract yet.** The worker first applies `TIMES >= 8`, then sets `mask32` and `mask128` separately using the measured curve condition `mean_curve >= 10/n`. The bootstrap slope mask is selected from the full 128-probe observed curve and then held fixed inside resamples. This is a data/probe-dependent mask, the 32 and 128 estimates can use different times, and mask-selection uncertainty is omitted. Freeze the exact E5 mask rule and hash/record its realized support; compare the 32 sensitivity on the identical frozen support or label it as a different-window sensitivity. For inferential intervals, either propagate the mask-selection procedure inside bootstrap draws or explicitly define the interval as conditional on a predeclared support.
2. **Return/curve uncertainty required by the proposal is absent.** The output reports per-time probe standard errors and bootstrap `ds` intervals, but no bootstrap return intervals or relative curve-RMSE interval. The paired curve vectors make these straightforward; define/freeze the statistic, interval method, and draw count (currently 2,000) and emit them. Exact-reference calibration gates must then evaluate all fixed times and both source measures separately.
3. **The production selection gate is still external.** The synthetic builder correctly rejects out-of-scope descriptors and marks a partial fixture `selection_complete=false`. `_verify_manifest` does not require full selection or validate the selection set/row count/uniqueness; `run_manifest` accepts those partial fixtures by design. A real manifest implementation must require exactly the 192 predeclared rows, fail closed on missing/duplicate/unverified entries, preserve native task IDs and exact frozen task objects, and bind verified release/state/metadata hashes in addition to the snapshot graph file. This synthetic API cannot serve as that adapter.
4. **Resource limits are recorded, not enforced or measured.** The worker calculates `128 × 512` matvecs and edge visits, and records thread environment, but it does not enforce one BLAS thread, a 3 GiB cap, a four CPU-hour cap, or stop on an exceeded limit. The current benchmark/test evidence does not establish wall time or RSS on a release-scale synthetic graph. A separate preflight and resource-controlled wrapper must enforce the caps and provide measured evidence before any real run.
5. **Retry verification should use one supported entry point.** `run_manifest` validates environment/protocol before `run_row`, but public `run_row` accepts a caller-supplied manifest hash without validating the manifest or current environment. Keep it private or require a verified manifest object/token. On a retry, also validate the payload’s recorded seed words, masks, and environment against recomputation or the exact expected payload metadata, not only the payload checksum and provenance fields. A checksum detects accidental damage but does not validate scientific content.
6. **Independent validation/calibration remains unimplemented.** The exact controls here are useful smoke tests, not the full gate: no square torus, tree orbit reference, separate independent validator implementation, independent seed-stream unbiasedness checks, numeric return-bias/interval-width calibration suite, or measured resource benchmark is supplied by this worker. The proposal correctly keeps real family50 analysis conditional on those gates.

The proposal’s new exact core-cell specification and domain-separated stream details are materially clearer. They do not remove the above implementation gaps. Grammar C/family51/52 exclusions are respected by this synthetic builder but have not been independently proven against any production manifest, which was intentionally not opened.

## Documentation/hash discrepancy

The implementation note says **13 passed** and lists test SHA `603dfdcd...`; current execution is **15 passed**, and the current test file hash is different. Update the implementation note before using it as evidence. Current source hashes:

- Worker: `8323938cf2358c6602205908f29d95300cf8c45103fb738855b8a48c91dea1f0`
- Tests: `8b988fd0dcd1aa41034c628641452454c31c8932b85fb0fc8438c828cb3ff076`
- Implementation note: `656ac3cf6e4cebc6eef17eced52ae019e999c6f45f68e1cddb0a21e79edbc737`
- Revised proposal: `8d84998cec62d1032b9b9a6ac9cb7de3c23e2db1f97a14ff02d87e108cd3bd98`

**Disposition:** good synthetic estimator/manifest mechanics for scratch validation. Do not freeze for family50 execution until the mask/uncertainty behavior, full native manifest gate, resource wrapper, and independent calibration/validator evidence are addressed in a separately reviewed implementation. No real-data job or release manifest is authorized by this review.
