# E6 scale candidate synthetic review

**Scope.** This is an analysis-method review using generated cycle fixtures only. It did not read pilot, campaign, or holdout outcomes, and it did not edit the frozen probe implementation. The fixture uses generations 3–8, fits on generations 3–6, and holds out 7–8.

## Source review

The protocol asks E6 to compare a constant scale, a diameter-proportional scale, and no resolvable scale by train/held-out relative error; retain censoring; compare correlation length, transport crossover, and relaxation; and repeat after maximal-matching contraction and ancestral birth-gadget grouping. Dimensions remain graph units.

Current `pilot_geometry_review._e6` is an extraction-only summary: it emits lists of correlation lengths, crossover cuts, and relaxation gaps with row indexes, plus a censored count. It does not group by condition, generation, root, or history; calculate relaxation time; evaluate held-out scale hypotheses; predict one observable from another; or aggregate either coarse-graining result. The native probe does produce both contraction mappings and statuses. Its ancestry grouping is correctly marked `PROXY_NOT_ANCESTRAL` when verified birth metadata is absent. `_transport_change` fits a one-segment versus continuous two-segment return curve; it does not itself test whether the fitted scale is constant or proportional to diameter.

So the missing work is in the result readout and calibration, rather than in the existence of the individual E6 probe fields. Any future readout must keep censored and unresolved estimates distinct from computed values, retain condition/history strata, and calculate train-only model parameters before held-out scoring.

## Synthetic method check

The standalone script implements the two numeric candidates as training-only fits: the training mean for a constant scale, and a through-origin scale/diameter slope for the proportional candidate. It scores both on generations 7–8 with relative RMSE. The no-resolvable-scale outcome is represented as an explicit unresolved status when all numeric estimates are censored or absent; censor boundaries are not treated as measured values. The cross-observable check fits `transport_time = A * correlation_length^p` on training sizes and predicts held-out values without imposing a relation between spectral, geometric, and transport dimensions.

The fixture recovers the known constant and diameter-proportional cases, leaves a fully censored scale unresolved, and predicts the held-out cross-observable relation exactly. Synthetic coarse-graining checks show that maximal matching on even cycles halves vertex count and diameter. A separate generated birth-gadget graph groups each parent with two explicitly labeled synthetic newborn vertices; this removes the pendant contribution to diameter. These checks show why contracted and original graph distances must be reported separately. They do not calibrate physical length or time.

| Check | Result |
| --- | --- |
| Constant candidate recovered | Pass |
| Diameter candidate recovered | Pass |
| Censoring retained, no imputation | Pass |
| Training-only cross-observable prediction on held-out sizes | Pass, zero synthetic error |
| Maximal-matching and synthetic birth grouping retain graph-unit labels | Pass |

## Gaps and limits

- The helper is deliberately not wired to campaign files. There is no grouped E6 result comparison or operational schema adapter here.
- Synthetic fixtures are exact by construction, use cycles and a simple parent-plus-two-leaf ancestry gadget, and do not test noisy, irregular, growth-generated graphs or estimator uncertainty.
- The test models a scalar scale per generation. It does not reproduce the spatial tag-correlation estimator, event-time transport analysis, spectral-gap solver, or their censoring/error behavior.
- No simultaneous intervals, history-level bootstrap, or model-selection uncertainty is calculated. Held-out winner labels are descriptive.
- The native output should be checked for a directly comparable `diameter` field and consistent graph units before applying this helper. The script intentionally accepts explicit scale rows rather than guessing conversions from size.
- A physical mapping remains unresolved absent an independently calibrated length/time or dimensional observable, as required by protocol.

## Reproduction and hashes

Run from the worktree root:

```bash
python docs/material-time/mg-rel-05/e6_scale_candidate_review.py
```

The command writes `e6-scale-synthetic-review.json` and reports its SHA-256. Script SHA-256: `da0043f80ed7a7302cb1f9e4b2049f908f3f92e48837a598316233ef58452310`.
