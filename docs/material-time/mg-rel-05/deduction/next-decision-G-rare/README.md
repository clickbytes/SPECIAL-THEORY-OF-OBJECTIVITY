# G-rare — prospective enriched passive forecasts

21 December 2026. **MG5-G-DEV-20261221-01.** The later untouched g5 module reduction improves continuous prediction of g6 passive gap contrasts in new histories, but the prospective enriched sample reveals substantial sign-classification uncertainty and false alarms. The archive's four-of-five detection record cannot be generalized as reliable classifier performance.

## Design and execution

[Protocol](PROTOCOL.md), code and finite sampling design tests were frozen before outcomes (`753404a75a`, `3e7c49e5fc`, `0d2f45250a`, `6546e02a91`). The independent namespace 0x47524152 allocated 128 attempts, both roots, q=.50 epsilon=.25 and original A4r2 passive match support. All 128 eligible predictions were completed in 4m45s. [The prediction index](prediction-index.json), all [raw predictions](predictions/), source hashes and [prediction manifest](PREDICTIONS.sha256) were committed at `4e0656abda` before any g6 draws. The frozen stratification selected all six negative predictions, all three near-positive predictions and eight random strong-positive predictions from 119 eligible. No replacement, extension or change in stratum caps.

The target stage completed 17/17 selected pairs (68 g6 arm gaps) in 1m25s. Independent four-solve sparse normalized gap references and guarded dynamic v3 endpoint inertia numerically resolved every target. [Independent graph audit](audit.json) verified all 128 prediction records and the fixed selection; native slot-ancestry reconstruction matched 34 untouched g5 hashes and all 68 g6 edited graph hashes (4.9s). No technical exclusions. The [full per-history target records](targets/) retain solver residuals, degree-preserving graph hashes, inertia counts and the numerical admission status. These are numerical gap references, not exact rational gap certificates.

## Outcome

| Forecast stratum | Population | Selected | Adverse F/S targets | 95% simultaneous finite-population adverse count bounds |
|---|---:|---:|---:|---:|
| negative | 6 | 6 | 2 | [2, 2] |
| near-positive | 3 | 3 | 1 | [1, 1] |
| strong positive | 119 | 8 | 0 | [0, 51] |
| total | 128 | 17 | 3 | [3, 54] |

Negative means paired mean log(far/short gap) < −1e−12. We observed two detected reversals (histories 75 and 113), four false alarms (64, 65, 82 and 117), and one definite missed adverse case (88). In particular, history 117 has forecast −.00413 and actual +.13273; history 88 has forecast +.08479 and actual −.02257. The six forecast-negative cases are a census, so their finite-population precision is exactly 1/3. The HT estimated adverse total is 3, with estimated sensitivity 2/3 (ratio, not unbiased). The simultaneous finite-population sensitivity interval [.0370, .6667] is very wide because only eight strong positives were independently measured. No population-level reliability or future sensitivity is established. Eligibility fraction exact 95% interval [.97159, 1].

| Fixed predictor | Design-weighted RMSE | Approximate design-normal 95% interval |
|---|---:|---:|
| exact g3 | .27413 | [.13896, .36192] |
| harmonic g5 | .08788 | [.05646, .11072] |
| quadratic g5 | .06803 | [.04461, .08524] |

The continuous score is a stratified HT MSE transformed to RMSE; uncertainty is a descriptive design-normal approximation with finite population correction, conditional on the eligible 128-attempt finite population. It omits superpopulation uncertainty. The two g5 models also beat exact g3 point error within each measured stratum. The quadratic model reduces design-weighted error by approximately 75% versus g3; however, g5 versus g3 compares different prediction times. The independent [earlier same-time prefix comparison](../next-decision-G-fresh/README.md) already supports the benefit of the module representation over updated fixed cuts. No new same-time cut comparison was added to this fixed rare-case design.

## Decision and replay

Retain the module reduction as a quantitative later-prefix forecast in the tested passive rule, with an explicit sign uncertainty/abstention discipline. The enriched design captures actual adverse cases but does not support a reliable rare-event classifier. The sign-specific result supersedes neither the historical archive nor the negative pre-edit forecast; all remain separate evidence. No active-growth, general universality, registered H4, or physical inference follows here.

[Report](report.json), [lane decision matrix](GEOMETRY-LANE.md), [source manifest](SOURCE.sha256) and [evidence manifest](SHA256SUMS) retain all evidence. `bash replay.sh` checks hashes, reruns the independent graph and design audit and recomputes the statistical report. `bash replay.sh full` additionally regenerates the predictions first, verifies their locked hashes, then independently reruns every target in a printed scratch folder. Computation uses one BLAS thread, 3 GiB VM and nice 10. The full targeted rerun has not been performed; independent target verification already uses multiple sparse solvers and inertia plus separate graph reconstruction.
