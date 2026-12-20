# Independent review of E5 trace-return calibration

**Date:** 2026-12-20
**Status:** Synthetic analysis review; no campaign rows or outcomes read. No release-pinned runtime source changed.

## Evidence reviewed

The regular synthetic study is [`e5_trace_return_benchmark.py`](e5_trace_return_benchmark.py), with JSON [`e5-trace-return-benchmark.json`](e5-trace-return-benchmark.json), raw rows [`e5-trace-return-raw.csv`](e5-trace-return-raw.csv), and report [`E5-TRACE-RETURN-BENCHMARK.md`](E5-TRACE-RETURN-BENCHMARK.md). The irregular study is [`e5_irregular_trace_extension.py`](e5_irregular_trace_extension.py), with JSON [`e5-irregular-trace-extension.json`](e5-irregular-trace-extension.json), raw rows [`e5-irregular-trace-raw.csv`](e5-irregular-trace-raw.csv), and report [`E5-IRREGULAR-TRACE-EXTENSION.md`](E5-IRREGULAR-TRACE-EXTENSION.md).

The analysis-only independent controls are [`test_e5_trace_independent_review.py`](../../../tests/test_e5_trace_independent_review.py), run with:

```bash
pytest -q tests/test_e5_trace_independent_review.py
```

Result: **4 passed**. The tests enumerate every Rademacher sign vector on a 4-cycle and a 4-vertex path at times 1–4, check both first moments and exact quadratic-form variances, preserve a common probe-row resample across a whole time curve, and compare the binary-tree depth-orbit weighting to direct all-vertex traces on a depth-2 tree.

## Estimator check

For a connected undirected graph, with row-walk matrix `P=D⁻¹A` and symmetric normalized adjacency `S=D⁻¹/² A D⁻¹/²`, `S=D¹/² P D⁻¹/²`. Thus the diagonal of `Sᵗ` equals the diagonal of `Pᵗ`.

For Rademacher `z` with independent entries and `E[zzᵀ]=I`, the uniform-source probe `zᵀSᵗz/N` has expectation `tr(Sᵗ)/N`, the mean return over uniformly selected vertices. The weighted probe `(pi*z)ᵀ(Sᵗz)` has expectation `tr(diag(pi)Sᵗ)`, the return averaged under stationary vertex mass `pi_i=d_i/(2M)`. The latter is not the uniform-source estimand on irregular graphs. B's implementations use these formulas correctly.

The independent exact controls verify that distinction on the path: the two expected returns differ at time 2, while each enumerated probe mean equals its corresponding exact `Pᵗ` diagonal average. For both symmetric and weighted quadratic forms, enumerated variance also matches `4 Σ_{i<j} C_{ij}²`, where `C=Sᵗ/N` for uniform weighting and `C=sym(diag(pi)Sᵗ)` for stationary weighting. On the regular cycle, the two estimands coincide. The binary-tree orbit weights also match direct traces: uniform orbit multiplicities are `(1,2,4)` and stationary orbit masses are `(2,6,4)/12` for its root, internal level, and leaves.

## Bootstrap and reference interpretation

Both implementations resample probe rows, not individual time cells. A single sampled row index is applied to the full return curve, preserving within-probe dependence over time. The resulting intervals describe Monte Carlo uncertainty conditional on the fixed synthetic graph and probe design. They do not measure between-history uncertainty, calibrate familywise coverage, or independently validate transfer to a held-out graph family. The 2,000 bootstrap replicates summarize the observed probe sample; the reported bootstrap fractions are descriptive proportions, without an additional interval for their own Monte Carlo uncertainty.

The irregular extension compares fitted `d_s` to the exact finite-tree slope on its shared mask and labels that scope. It appropriately makes no continuum-dimension claim. The regular benchmark instead sets `target_ds` to 1 for cycles and 2 for tori, and `ds_bootstrap_within_5pct` compares each bootstrap estimate to that continuum target. Its report table also displays `exact_finite_window_ds`, which is 0.9877609 for the cycle and 1.9755218 for both tori. These are distinct references. The bootstrap column is therefore not the fraction within 5% of the exact finite-window fit. This does not invalidate its continuum-target calculation; it is a labeling/interpretation issue. A future report should show both finite-window and continuum-target fractions with explicit names, without changing frozen protocol thresholds.

At the reported values, the finite-window regular references are about 1.22% below their continuum targets. All reported continuum-target bootstrap fractions happen to be 1.000 at both probe counts. That result is conditional on the fixed graph and these bootstrap samples, not evidence that the estimate is unbiased for continuum dimension or has familywise 5% precision.

There is a smaller bookkeeping difference: the regular JSON's `m` is assigned `S.nnz`, the number of directed adjacency nonzeros (twice the undirected edge count), while the irregular JSON's `m` is the undirected edge count. This does not affect the estimator or results, but the field should be renamed or standardized before cross-study comparisons.

## Numerical results and scope

Regular controls use 32 and 128 probes on cycle `N=4096` and tori `128²` and `256²`, each with 13 fit times. Their reported return relative RMSE values range from 0.00159 to 0.01374. Irregular controls use complete binary trees of depths 6 and 12; the shared uniform/stationary mask contains 5 and 13 times respectively. On depth 6, 32 probes give finite-tree-slope bootstrap mass within 5% of 0.4055 (uniform) and 0.3875 (stationary); 128 probes raise these to 0.9885 and 0.9255. Depth 12 reports 1.000 for both estimands at both probe counts. These are observed conditional bootstrap masses, not independent repeated-run success rates.

The exact-enumeration tests are deliberately small and establish formula correctness, not high-probe calibration at production graph sizes. The existing synthetic results support Hutchinson trace probing as a correctly targeted alternative for return curves. They do not establish precision for the full E5 family, source-uniform MSD/ball-volume behavior, or a transfer rule. No numeric sample-size recommendation follows from this audit.

## Exact source and evidence hashes

SHA-256 at review time:

| File | SHA-256 |
| --- | --- |
| `e5_trace_return_benchmark.py` | `a92abb9878cebad6559ca08a1a3ba51fd84db16dbd72a0a4e9f6fbcaaaaf89cd` |
| `e5-trace-return-benchmark.json` | `458af84d4c8a99d567c8fa4bccdb67946346eca8919a238b6d1022008bdbb1ec` |
| `e5-trace-return-raw.csv` | `eca7c2a65368abb39154508a34f00db1a8c81d2a8937e109e16370ec864283f3` |
| `e5_irregular_trace_extension.py` | `e2d77b356ce98fcebd3197e6789661d15f148802cdafd8826e5f7ab4c0c9e4d7` |
| `e5-irregular-trace-extension.json` | `0f4268cf78a688fc6334c6764cf0f5e0017d141fc76693ef423bc0815862edc2` |
| `e5-irregular-trace-raw.csv` | `391082e4700a253558b40c2ce03ba7f87b2a4a8cea48605784abb2de3a5215c6` |
| `test_e5_trace_independent_review.py` | `530b27c9b440094d94f218ad2c941ed64e45c7051b288d7226ab6d92ea1c7c15` |

**Next unresolved question:** whether a preregistered probe budget and estimator can meet the frozen return-curve and dimension precision criteria across the required graph/history family, with independent history-level validation. This synthetic audit does not answer it.
