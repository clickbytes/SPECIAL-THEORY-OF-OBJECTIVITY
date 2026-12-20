# E5 cross-rule model comparison synthetic review

## Source review

Protocol E5 requires power and log/exponential alternatives, common versus separate models, training-only finite-size corrections, and held-out rule/size transfer. It specifies one global prefactor per observable per rule, set on training data and applied unchanged to held-out data; graph-specific prefactors are prohibited.

The existing `finite_size_scaling_curves` helper groups each condition with `grammar` included in the key, estimates `dH`, `ds`, and `dw` within that grammar, and applies one training-only pooled RMS prefactor per curve type within the grammar. It checks normalized curves at held-out sizes and reports both `N*P(t)` and an independent `ds`-aware return normalization. This obeys the no-per-graph-prefactor restriction for the current curve-transfer path.

It does not compare shared versus rule-specific exponents, nor power versus exponential curve families. Its exponent step is an asymptote-plus-`N^-beta` correction selected from a fixed beta grid, not a competing curve-shape model. The current unit test checks held-out curve normalization and the independent return alternative, but not leakage of fitted per-graph amplitudes or discrimination against a small-world exponential control.

## Synthetic checks

The new standalone helper compares four model forms: power or exponential radial dependence, each with a shared exponent/rate across rules or separate exponents/rates. Every model gets exactly one training-fitted amplitude per rule. It scores generations 7–8 after applying the training-only per-rule RMS normalization; held-out graphs have zero fitted parameters.

Three generated fixtures produce the expected descriptive winners:

- Shared power law: power with shared exponent.
- Distinct rule power laws: power with separate exponents.
- Exponential small-world control: exponential shape.

This verifies the mechanics and the group-level prefactor restriction on noiseless synthetic functions. The result is a model-comparison point check, not an equivalence or uncertainty test.

## Limits and next step

These fixtures have no noise, no finite-radius saturation, and unchanged underlying curves across generations. They do not calibrate the actual ball-volume estimator, stochastic walk uncertainty, initial-graph/schedule strata, or finite-size correction selection. The immediate next step is a separate analysis-only adapter over frozen E5 records that fits common/separate plus power/exponential candidates on each predeclared training window, applies only the training per-rule prefactor to held-out curves, preserves missing/short-window statuses, and reports whole-history uncertainty. It should be tested on these fixtures before it is given any pilot or holdout input.

## Reproduction

```bash
python docs/material-time/mg-rel-05/e5_cross_rule_model_review.py
```

Script SHA-256: `eb672f767bf5b323288a9bd6a82a0c68b1689162a596eb9aa73aa5ab353b8a51`.
