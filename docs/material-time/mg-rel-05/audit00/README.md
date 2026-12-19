# MG-REL-05-00 — independent audit and historical recreation

Status: COMPLETE, 2026-12-20. Source commit `a274bdaf5e70f516a1e4d4f3ef10cc8326d8fc54`, detached worktree `STO-MGREL05-history`. The native source repository and its historical data are preserved. Generated reconstruction checkpoints live under `audit00/data/` and are separate evidence. Historical recreation reuses Family 8 seeds and is a reproducibility check. The independent small fixtures use separate synthetic inputs. These checks do not add independent scientific histories.

## Historical manifests and exact status commands

`status.sh` reproduces the specified status/audit/comparison commands in the detached historical `docs/material-time/mg-rel-04` directory, with single-thread BLAS and 3 GiB VM cap. `status.log` records their complete output. `manifests.py` computed both historical manifests before and after the commands. Both tracked Git status snapshots were clean. The deep-stage manifest matched 406/406 entries, and the earlier cheap-stage manifest matched 5742/5743 entries both times. The sole mismatch was `depth-results.json`, which was superseded by the authorized focused depth stage. The expected earlier hash `2aad8684fd3d9e0cc973164c104da16c1e19e37f41e4126f1660ab29b5b74e9f` is exactly the SHA256 of the Git blob at `0e597aaafa02b561f5b089a44cd11fc94134200a:docs/material-time/mg-rel-04/depth-results.json`; the current file hash is `e41aee30e8074e5d49f5c1f97ca9c714d8f5e34fc98f112dc95f080ee4323154` according to the final deep-stage manifest. Status reproduction introduced no changed tracked files or new manifest mismatches.

The native status reproduces 204/204 cheap histories, 2,040 cheap rows, 1,984 eligible depth cells, 324 focused computed cells and 1,660 remaining pending cells. The depth audit confirms 192 spectra, 324 nested stages, 191 exact-prefix spectra, 132 mode records and 264 verified projector ranks. The comparison reproduces the paired rank-16 trap-share outcomes. Independent arithmetic in `raw_aggregate.py` also reconstructs the six-history g7 10% matched F64 benefits (.127392275 and .131020317), rank-16 trap-share benefits (.110015925 and .124231258), and PR benefits (.027579818 and .023917550; both 95% intervals include zero), with identical bootstrap intervals using the declared independent Family 8 seed words. The active root-gap 95% interval [-.0306576,.0718562] and cumulative interval [-.0328412,.0771460] also exactly match. These remain exploratory scope-selected results.

## Independent small fixtures

`small_controls.py` performs brute edge-removal BFS, complete enumeration of all tag vectors on an irregular eleven-edge graph, and a dense reference eigendecomposition. Five bridge fixtures include an even path with a tied smaller-side split, nested bridges, a cut joining two cycles and a bridgeless cycle. Native F16/F64 masks and bridge counts exactly match the brute enumerations. The two-cycle bridge has F64=31/132; the 130-node path has F64=128/130; the 128-node path has F64=127/128 under its deterministic tied-side convention.

All 2,048 tag vectors and three parameter pairs reproduce the pair-kernel identity within 8.33e-17 and expected one-step drift within 6.16e-17. Complement probabilities sum exactly to one. The independent tag-neighbor delta agrees with the native incremental delta within 1.05e-17. A 6D hypercube provides an intentionally degenerate synthetic spectral fixture outside the degree-three growth domain: the rank-8 and rank-16 cutoffs each expand to rank 21, PR and mask-share agree with dense eigenspaces within 1.2e-16, two-start overlap is 1, rotation invariance error ≤2.78e-16, and maximum Ritz residual ≤2.60e-15. All results are in `small-controls.json`.

## Historical deterministic recreation

`recreate.py` imports only code from the detached historical source. It changes the output root and data directory for regenerated checkpoints. For q=.50, ε=.25, history 121, both roots and both candidate/shuffle branches, it regrows g3–g6 first and then g7 using Family 8 exact historical seeds. It recomputes 0%, 2% intermediate and 10% perturbations, complete cheap diagnostics, multiscale traps, and sequence files. The first launch encountered a pathname invariant in the trap audit and stopped before the first g6-completion checkpoint. `recreate-attempt-01.log` preserves that failure. Correcting only the isolated output root resolved it, and the partial locally produced rows resumed safely. No historical input snapshots or observations were copied to the recreated data directory.

All four histories and all 112 cheap, trap, sequence and snapshot files are byte-identical by SHA256. Full depth recreation is complete, 40/40 scoped cells. It uses the same original or exact-prefix spectral runner as the archived record. Forty planned scoped measurements cover g6 and g7, base/10%/degree-match spectra and base/10% projectors. For each computed measurement, `recreation-progress.json` records numerical and non-numeric discrepancies, source/recreated digests, random snapshot comparisons and timing. All 24 spectra (16 two-stage and eight one-stage) and 16 projector records match every historical scientific field exactly, with 32 verified projector ranks. A separate final comparison establishes that each of the 40 JSON records differs from its historical counterpart only in the wall-clock `seconds` field. Numerical-continuation metadata also matches. All eight degree-matched random snapshots are byte-identical. The recorded cheap and depth compute wall times sum to 104.34 s and 1,784.94 s respectively, at one active compute lane. A single compute lane is used with the same FP64, BLAS1 and 3 GiB settings. The small fixture run temporarily paused that lane, followed by immediate resumption.

Reproduction from the historical checkout, with the audit directory path set to this new worktree:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python /path/to/audit00/manifests.py before
bash /path/to/audit00/status.sh
python /path/to/audit00/manifests.py after
python /path/to/audit00/small_controls.py
python /path/to/audit00/recreate.py
```

The scoped audit is complete. `recreation-final.json` records final coverage and discrepancy classification, while `AUDIT-MANIFEST.sha256` pins the durable evidence of this audit. The authoritative scientific results remain the immutable historical commit and its manifests.
