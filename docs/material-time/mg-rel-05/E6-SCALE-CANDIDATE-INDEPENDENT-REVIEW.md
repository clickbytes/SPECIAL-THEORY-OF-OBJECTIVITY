# E6 scale candidate independent synthetic review

**Scope.** This review inspects only `e6_scale_candidate_review.py` and its named synthetic JSON artifact. Added tests use small generated rows in memory; no campaign files or results were opened. No frozen runtime or release-pinned file was changed.

## Independent checks

Command:

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_e6_scale_candidate_independent.py
```

Result: **5 passed**. The checks verify that the proportional fit uses training generations only, censored rows are excluded and counted, all-censored inputs remain unresolved, and the reported descriptive winner can change when held-out values change. Two boundary checks expose current behavior: `COMPUTED` rows with a null numeric value are omitted from `n_computed` but not added to `n_missing_or_failed`; and an all-zero holdout gives undefined relative RMSE for both candidates, causing `min()` to raise `TypeError` while selecting the winner.

The in-memory noisy example is deterministic and confirms the fitting formula, but it does not establish model-selection error rates or predictive coverage. The checked-in synthetic JSON reports exact recovery for noiseless constant and proportional fixtures, all-censored unresolved status, and a near-zero held-out error for a known power relation. Those are code-path controls, not evidence about the campaign.

## Method gaps

- `descriptive_winner` is selected using held-out error, then those same values are presented as the held-out score. This is descriptive comparison, not an unbiased evaluation of a selected model. Keep the label descriptive or use nested/independent validation for selection and scoring.
- No predictive intervals, parameter uncertainty, bootstrap, or repeated-history resampling are returned. The helper cannot support claims about predictive uncertainty or uncertainty in the winning model.
- The scale fit is unweighted least squares and assumes independent, comparably precise numeric observations. It does not propagate estimator uncertainty or model right censoring; censored values are simply excluded. A censored-likelihood/sensitivity analysis is needed if censoring is informative.
- `_cross_observable` keys rows only by generation and observable. If there are multiple roots or histories at one generation, later rows overwrite earlier ones, so it silently discards pairing and cannot preserve whole-history dependence. A row with a nonpositive numeric value is silently excluded rather than counted as unresolved.
- Missing accounting is status-only: a `COMPUTED` row with null/non-finite value or invalid diameter is excluded from fitting but not reflected in the missing count. The zero-valued held-out case also needs a defined scale metric or unresolved status instead of a crash.
- The present helper is a synthetic scalar-row utility; it is not an E6 production adapter, does not aggregate condition/root/history strata, and does not establish physical units.

## Evidence hashes

- Helper `e6_scale_candidate_review.py`: `da0043f80ed7a7302cb1f9e4b2049f908f3f92e48837a598316233ef58452310`
- Named synthetic artifact `e6-scale-synthetic-review.json`: `d63bd17600c7c1825b4195b19b4a627949f835da15f706a98a6c6bfa3ca246a5`
- Independent test `tests/test_e6_scale_candidate_independent.py`: `38d3f356e828473723769daa0a487ad927b6d4f64000f321fc0789ea6f0378a5`

**Conclusion.** The helper is a useful exact synthetic check for training-only point fits and explicit all-censored status. Its held-out winner is exploratory, and it currently has no predictive uncertainty. The identified accounting and zero-holdout edge cases should be addressed before using it as a production readout.
