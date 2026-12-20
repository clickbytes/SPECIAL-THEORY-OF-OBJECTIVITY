# E6 grouped synthetic analysis adapter

**Scope.** Added a standalone analysis-only utility and in-memory tests. It has no file reader or campaign adapter and did not open campaign files or results. The earlier helper and its evidence remain untouched.

## Behavior

`e6_grouped_synthetic_analysis.py` accepts one row per `(observable, generation, history, root)`. It rejects duplicate keys, counts numeric missing/invalid rows separately from censored rows, and treats numeric zero as a valid value. All-censored/no-resolved inputs and insufficient train/holdout cases receive explicit unresolved statuses.

The two candidates are a constant and a through-origin diameter-proportional scale. Their selection uses pooled leave-one-training-generation-out RMSE only; held-out generations do not enter selection. RMSE is absolute in the supplied units, so a zero-valued holdout is defined. The bootstrap resamples history IDs as clusters, retaining all roots and generations for each draw. It reports selection frequencies, intervals for CV and holdout RMSE, aggregate prediction intervals, and per-generation/root mean prediction intervals.

Focused command:

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_e6_grouped_synthetic_analysis.py
```

Result: **5 passed**. Synthetic checks cover noisy proportional data, constant data, holdout changes not affecting selection, paired/reproducible history bootstrap, separate roots, null and censored counts, zero holdout values, all-censored status, duplicate-key rejection, and one-history uncertainty status.

## Limits

- The bootstrap assumes histories are exchangeable sampling units and reports percentile intervals. Four histories in the fixture only verify code paths; they do not justify coverage claims. Small history counts need cautious interpretation.
- Train and holdout generations may share the same history IDs. This targets prediction at later generations for the represented histories; it does not estimate generalization to entirely new histories. The paired bootstrap preserves this dependence, but does not remove it.
- Censored numeric scales are excluded, not modeled with a censored likelihood. If censoring depends on the latent scale, the resulting fits can be biased. Missingness and censoring mechanisms need independent specification.
- Candidate set and scale forms are fixed and simple. There is no physical calibration, uncertainty model for each input estimator, multiple-observable joint model, or familywise inference.
- Input rows must already have validated values, status, diameter, root, and history identity. This utility does not verify native artifacts or provenance and must not be used as a production adapter without that layer.

## Hashes

- `e6_grouped_synthetic_analysis.py`: `202e4316b4a8bc7de269eaff325b9639ba0d853365c6f3e593565c026b7bf982`
- `tests/test_e6_grouped_synthetic_analysis.py`: `cdec311bfb7af4a1c0fc7a48c421faa2cfc1e9def1e08d60a8581942bc36b016`
