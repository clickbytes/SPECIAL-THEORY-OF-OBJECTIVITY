# E5 transformed common-domain synthetic review

This analysis-only fixture constructs native probe-shaped records for synthetic A/B training rules and a synthetic C holdout. It reads no campaign data. Training is generations 3–6; held-out generations are 7–8. The fixed protocol masks are applied before transformations, and any record with fewer than four valid points remains unresolved.

For training rows, the helper estimates `dH`, `ds`, and `dw` independently from the fixed volume, return, and MSD masks, then fits each training-global estimate as an asymptote plus `c/N^beta` over the frozen beta set `{0.25, 0.5, 1}` chosen by training RMSE. It applies the standard coordinates and amplitudes: `V/N` against `r/N^(1/dH)`, `N*P` against `t/N^(dw/dH)`, and `MSD/N^(2/dH)` against `t/N^(dw/dH)`. Each A/B rule gets one RMS prefactor per observable from training rows. The synthetic held-out C curve receives the pooled A/B training prefactor reference, with no C or per-graph amplitude fit. Scores use only the exact overlap of transformed x domains, with log interpolation and relative RMSE.

The paired history bootstrap samples whole history IDs and applies each draw jointly to both training rules, roots, all three observables, and held-out C rows. It re-estimates dimensions and training prefactors inside each replicate. This verifies the method mechanics but is expensive even at 200 replicates; no production-scale cost inference follows from the tiny fixture.

## Limits

- The exact synthetic power functions do not reproduce the estimator's noisy finite-graph distributions or finite-size saturation.
- The function uses a shared training-global dimension for each observable in the transfer transform; it does not yet compare separate-rule FSS exponents or power/exponential alternatives inside the transformed-x analysis. Those alternatives are covered separately by `e5_record_adapter.py` on raw x.
- Bootstrap intervals are synthetic method checks, not confirmatory intervals or equivalence decisions.
- The existing raw-record adapter's limitations remain: it is not the final campaign adapter, and this work does not read pilot, blind, or holdout outcomes.

## Reproduction

```bash
python docs/material-time/mg-rel-05/e5_transformed_fss_review.py
```

Script SHA-256: `d8f7fa34dfee41bb155b92cb5b874e1e6615d9d711b2f8d6d3da8ce0253a28ba`
Synthetic output SHA-256: `c0a9ffb36421721e7576070d070f25e6d7724d6e089b0ad0438fb67a46a4ff38`
