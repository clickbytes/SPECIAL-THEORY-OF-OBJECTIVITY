# E5 finite-size and margin calibration review

## Fixture

This separate synthetic calibration adds finite-size saturation, history-correlated slope variation, pointwise log-curve noise, imposed rule exponent differences, and a small-world exponential volume control. It uses eight histories, two roots, generations 3–8, and fixed training g3–g6 / held-out g7–g8. The volume is capped at N, return is floored at `1/N`, and MSD is capped at the synthetic diameter squared. Fixed windows require four points and retain short-window failures. Each 95% interval below comes from 500 whole-history resamples.

The exponent summaries compare B/A training asymptotes after the predeclared `N^-beta` finite-size fit. The curve-margin calibration keeps the training-only prefactor reference and imposes a known full-curve amplitude difference on synthetic C. It tests zero, 10%, and 20% changes against the 10% normalized curve threshold.

## Results

- **Exponent differences:** with 5% pointwise log-curve noise, imposed 5% exponent differences produce difference intervals that exclude zero for volume, return, and MSD. Their intervals overlap or touch the ±5% band for all three observables, so this fixture does not establish a clean classification at the 5% margin. At 10% imposed differences, all intervals exclude zero. At 1% noise, low-noise null return `ds` has a small positive finite-size bias: its interval `[0.0007, 0.0059]` excludes zero despite no imposed difference. That nominal false positive blocks any uncorrected claim of calibrated type-I error.
- **Curve margin:** with no imposed change, the RMSE interval is `[0.0233, 0.0292]`, below 10%. For an exact 10% curve amplitude change, measured RMSE is 10.34% and the interval `[9.99%, 10.81%]` straddles the boundary; only 3% of resamples fall at or below 10%. This is inconclusive at the declared margin. A 20% change gives `[19.10%, 19.70%]`, clearly above 10% for this fixture.
- **Shape alternatives:** the power control has held-out relative error 1.08% under power and 180.39% under exponential. The small-world exponential control has 1.00% under exponential and 36.30% under power.
- **Missing support:** the three-point control is retained as `UNRESOLVED_SHORT_FIXED_WINDOW`. The separate transformed-FSS adapter fixture retains an explicit `UNRESOLVED_NO_COMMON_DOMAIN` case; this calibration JSON also records a disjoint training/held-out x interval as unresolved.

These are synthetic finite-sample behavior checks. They are not familywise power calculations and do not support campaign decisions. The low-noise null bias is a concrete reason to retain model uncertainty and correction diagnostics before using a 5% rule.

## Reproduction

```bash
python docs/material-time/mg-rel-05/e5_fss_margin_calibration.py
```

Script SHA-256: `9d57eb76a099a0ce4a9ec933b624cc08ba9194da8063797c55676aa3bf55ca54`
Synthetic results SHA-256: `3fe97cb012c1dad3eafd80fc97e1522364c1e6a27c80c2ac80d7acd449641562`
