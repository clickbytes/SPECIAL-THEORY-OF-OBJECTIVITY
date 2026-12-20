# G-prefix — later untouched volume partly improves the cut forecast

**MG5-G-DEV-20261220-02. Exploratory negative transfer decision with an exact invariant.** In 144 existing paired passive histories, reweighting the original cut library by the later untouched g5 degree masses improves the point error on all four contrasts. The competing-cut predictor still loses to the measured g3 edited gap on each contrast and detects none of the five g6 far/short reversals. The single-cut conductance ratio cannot change under this reweighting.

## Invariant and time of prediction

[Protocol](PROTOCOL.md) and [code](prefix.py) were frozen in commit 91f6938c93 before readout. The [earlier cut test](../next-decision-G/README.md) predicted from untreated g3 and proposed edits. This follow-up additionally exposes the untouched g5 growth prefix. It uses no treated g5 spectrum for its new cut prediction, although we independently reconstruct the treated graphs to check the passive invariant and compare their archived gaps as a retrospective benchmark.

Label each g3 vertex uniquely. Give new vertices the parent first endpoint's label. Under oriented passive common births, internal edges and first leads remain within that label, and the second lead retains the original cross-label endpoints. Thus the multiset of cross-label edges retains the entire g3 edge list. The total degree mass of each label is shared between arms. For any cut C of labels at level g, let b_a(C) be the number of crossing g3 edges in arm a, and v_g(C) the smaller of the two inherited degree volumes at g. Then

\[
\Phi_a^{(g)}(C)=\frac{b_a(C)}{v_g(C)},\qquad
\frac{\Phi_h^{(g)}(C)}{\Phi_l^{(g)}(C)}
=\frac{b_h(C)}{b_l(C)}.
\]

The common denominator cancels for a fixed cut. Taking the minimum across cuts does not generally commute with the ratio, since minimizers can differ between arms and can change with g. That is the only new degree-volume information in this estimator.

The replay checks g3 and g5 edge digests, control-first-endpoint agreement at every substitution, equality of all 174 labeled degree masses among arms, and exact multiset equality of cross-label edges against each g3 arm. All 1,120 g5 graphs and all 800 rootwise contrast records pass. This verifies the inherited conductance of every label partition at once. No new spectra or fresh histories are generated. Both archived evidence manifests pass, and the g3 predictor repeats each previously recorded score to tolerance 1e−12.

## Forecast results

As in the earlier report, the target is the observed g6 log gap ratio, pooled over both roots of each history before loss. The table shows RMSE. The measured g5 edited-gap ratio is an information-richer benchmark. It was never used in the reweighted cut prediction.

| Cohort / contrast | Single cut at either level | Multiple g3 | Multiple reweighted by untouched g5 | Exact g3 | Exact g5 |
|---|---:|---:|---:|---:|---:|
| A4r2 middle/short | .42927 | .26395 | .25211 | .18125 | .05526 |
| A4r2 far/middle | .85964 | .27214 | .23204 | .22775 | .06942 |
| A4r2 far/short | 1.03210 | .38054 | .31773 | .26527 | .06450 |
| cut8pilot high/low | .82474 | .35648 | .29467 | .17879 | .05200 |

Whole-history paired MSE differences (new minus old) for multiple cuts. Each interval is pointwise descriptive from 20,000 common resamples.

| Contrast | Delta vs multiple g3 | Pointwise 95% interval | Delta vs exact g3 | Pointwise 95% interval |
|---|---:|---|---:|---|
| A4r2 middle/short | −.00611 | [−.02434, .01210] | .03071 | [.01303, .05020] |
| A4r2 far/middle | −.02021 | [−.04260, −.00113] | .00197 | [−.01683, .02114] |
| A4r2 far/short | −.04386 | [−.07707, −.01069] | .03058 | [−.00518, .07628] |
| cut8pilot high/low | −.04025 | [−.08592, .00358] | .05487 | [.02776, .08286] |

Single-cut reweighting gives the identical predictions apart from floating-point roundoff, as the invariant requires. The minimum library winner changes between g3 and g5 reweighting in 110/256 far arms and 126/256 short arms in A4r2. The new volume information improves several scores but the predeclared requirement to outperform exact g3 is not met.

| Contrast | Actual adverse histories | Multiple g3 caught | Reweighted multiple caught | Measured g3 caught | Measured g5 caught |
|---|---:|---:|---:|---:|---:|
| A4r2 middle/short | 15 | 0 | 0 | 4 | 11 |
| A4r2 far/middle | 19 | 0 | 0 | 4 | 18 |
| A4r2 far/short | 5 | 0 | 0 | 1 | 3 |
| cut8pilot high/low | 9 | 1 | 2 | 5 | 8 |

Full sign counts, all adverse-row predictions, and root-balanced loss are in [summary.json](summary.json). [forecasts.csv](forecasts.csv) preserves the 800 rootwise records. This is not a new independent test and the pointwise intervals are not family-wise confirmation.

## Decision and limitations

Degree-volume drift contributes to the quantitative error of a finite-library conductance predictor. Knowing exact later untouched volumes is still insufficient to recover the observed reversals. The result strengthens the case for preserving information about actual slow modes, weighted paths or a richer reduction of the graph. Exact g3 edited-gap computation is cheap and should be a baseline for any future prospective edit-choice test. Exact g5 treated gaps are much better predictors on this archive where later intervention measurements are available. Any future model must explicitly specify which prediction time and observations are available. The related [size-transfer analysis](../size-transfer/README.md) already shows this later-prefix information advantage.

No new validation stream, selection, grammar, solver release or H-level promotion follows. The label argument depends on passive common births, oriented slots and first-endpoint agreement. It cannot be reused for independently evolving active interventions without a separate proof.

Reproduce with `bash replay.sh` from this directory. The original run took 53.9 seconds at one BLAS thread, 3 GiB VM cap and nice priority 10. The executable verifies the frozen source, prior G evidence and this evidence manifest, reconstructs the archived cases in a temporary sibling directory and compares both output files byte-for-byte. The archived source is pinned by the preceding G checkpoint at b8099da679 and original research source aa0be4ccf9a2e67019d4bded891362b905517b30.
