# E5 trace worker follow-up independent review

**Scope.** Result-blind follow-up of the current synthetic worker, scratch validator, focused tests, implementation note, and proposal. I ran only the named synthetic test suite. No release manifest or family50 output/row/snapshot was opened; no real trace job was run.

## Changes verified

The focused command `pytest -q docs/material-time/mg-rel-05/tests/test_e5_trace_manifest_worker.py` passes: **16 passed**. The update:

- Narrows the proposed core to 160 rows, generations 3–7, ledger labels TD/B, and records the TD-to-protocol-A alias. No g8/g9 expectation remains.
- Refuses incomplete manifests by default. Partial fixtures run only with explicit `allow_partial_test=True`, and outputs remain `SYNTHETIC_ONLY`.
- Keeps the deterministic row-key/domain-separated Rademacher and bootstrap streams, records entropy words and ordered probe hashes, and tests exact nested first-32 prefix equality.
- Uses one full-128 protocol mask for the 32-probe estimate and conditional bootstrap, then reselects `t>=8, P>=10/N` per probe-bootstrap draw for an additional `ds` interval with unresolved-draw count.
- Emits probe-trajectory return intervals, relative bootstrap RMSE versus the full-128 curve on the fixed support, and paired uniform/stationary `ds` uncertainty.
- Adds a separate validator with cycle analytic references and a dense-transition irregular reference; tests include a cycle scratch-gate pass and an irregular-star return comparison.
- Adds a per-row 3 GiB `RLIMIT_AS` cap and a total 4 CPU-hour `process_time` guard in the sequential manifest runner.

These are real improvements to the synthetic method and audit trail. The code remains synthetic-only; it does not create or validate a production family50 release/state/metadata manifest.

## Remaining review conditions

1. **Mask gate needs a precise interpretation.** The worker applies the preregistered observed-curve rule `mean128>=10/N`; the validator instead constructs `expected_mask` from the exact reference curve and requires equality with the worker mask. This is a useful *oracle mask-stability gate* for scratch data, but it is stricter than checking that the worker followed its predeclared rule. State that explicitly and keep the actual realized worker mask for exact finite-window bias calculation, or define the fixed mask independently of observed/exact returns. Add a synthetic near-threshold case where estimated and exact masks differ so the intended PASS/FAIL/UNRESOLVED outcome is explicit.
2. **Thread cap is not enforced when variables are unset.** `_verify_manifest` accepts `None` for each recorded BLAS/OpenMP variable. An unset environment variable does not guarantee one backend thread. Set the libraries to one thread through a supported runtime control (or require explicit `"1"` and inspect actual pools) before calculating the manifest environment hash; add a test for unset/multithreaded backends.
3. **Manifest completeness is still trusted as a boolean on input.** `build_synthetic_manifest` computes `selection_complete`, but `_verify_manifest` only checks that flag and budget scalars; it does not recompute the expected `(history, root, generation, grammar)` set, require 160 rows, compare declared count to `len(rows)`, or verify row IDs are the canonical IDs. A caller can edit a synthetic manifest and recompute its unkeyed checksum while leaving an asserted `selection_complete=true`. The real adapter is already an explicit blocker, but the synthetic verifier should also recompute these invariants and test forged completeness before it is treated as a frozen manifest pattern.
4. **Resource evidence is still incomplete.** CPU time is checked between rows, so a last row can take the total past 4 hours before detection. The row/matvec caps are checked, but no release-scale synthetic cost/time/RSS calibration exists. The 3 GiB `RLIMIT_AS` is a useful hard virtual-address cap but can fail on platform/library address reservations; keep this Linux-specific and measured. Scratch CPU/memory evidence must precede any release approval.
5. **Independent exact suite is partial.** The validator is independent of the worker and useful, but current tests cover cycle and irregular star only. The proposal still names square-torus and orbit-weighted tree references plus independent-seed/unbiasedness checks. Keep the validation gate open until these controls and exact masks are covered.
6. **Production provenance remains outside this module.** The synthetic descriptor hashes an NPZ graph and row object, but it contains no native task ID/release check, scheduler-state gate, or verified metadata sidecar hash/status. The proposal correctly requires a separately reviewed 160-row adapter. Do not treat this synthetic worker or its scope aliases as evidence that the actual family50 manifest is complete.

The bootstrap additions are conditional within-graph probe uncertainty. They do not replace paired whole-history resampling for any aggregate. `relative_rmse_vs_full128_mean` is variability around the sampled full-128 curve, while exact-reference curve error is calculated separately by the scratch validator; preserve those labels distinctly.

## Documentation and hashes

The implementation note now correctly says 16 focused tests and lists current worker/validator/test hashes. Its proposal hash is stale: the note cites `31b3c4df...747a174`, while the current proposal hash is `49768dba8538dd57c6368a071f97cec23b08cdddaa0f5584e35eec405c1ad040`. Refresh that reference before freezing.

- Worker: `1048294ce7728a7608bef4284b8bd3c589c4b5ce3570893cfbfa8ecd14853efb`
- Scratch validator: `8a1bc8acca24151e779606e6f4e0a85474dace6311d24f442c6e0f1dfddc801d`
- Tests: `0e5d780eb9fd6c05dc2b3f0fc279bfde3e4a355c9237f207efca0b4e9e604a2b`
- Implementation note: `0e27d5991214a9928bd5573c262ca4e9312f772a81920051fc3c195ce1e53789`
- Current proposal: `49768dba8538dd57c6368a071f97cec23b08cdddaa0f5584e35eec405c1ad040`

**Disposition:** the synthetic revisions address the earlier estimator/uncertainty/test concerns well. Keep family50 execution blocked pending the mask-gate definition/test, actual one-thread enforcement, strict manifest set verification, remaining independent exact controls, resource-scale scratch evidence, and separate production release/state/metadata adapter review.
