# G-modes — passive descendant modules carry predictive spectral information

**MG5-G-DEV-20261220-03. Exploratory later-prefix prediction and negative pre-edit result.** A two-terminal reduction of the untouched g5 descendant modules predicts the later g6 spectral-gap contrasts substantially better than the previous fixed-cut libraries. Its first-order harmonic model detects four of five paired far-versus-short reversals in the existing A4r2 archive, with no false negative-sign alarms. The second-order correction is closer to exact g5 gaps and to the g6 targets in mean squared log error. A fixed virtual one-step tag-conditioned model at pre-edit g3 fails the registered criterion against exact g3 gaps.

All 144 archived histories, 288 roots and 832 edited arm records pass. These are development results on the previously studied histories. The new later-prefix predictor observes untouched g5 growth, while the pre-edit experiment uses g3 alone.

## Mechanism and relation to existing reduction

[Protocol](PROTOCOL.md) and [code](modes.py) were frozen in commit fc79150fd7 before scoring. Source 4c1429c151, including the two [earlier](../next-decision-G/README.md) [cut experiments](../next-decision-G-prefix/README.md). Historical [static transport reduction](../../runs/NEXT-96/hour1/Q/ancestral-transport/README.md) supplies a checked independent conductance recurrence. The existing [dynamic Schur prototype](../../runs/NEXT-96/hour1/Q/spectral-reduction/PROTOCOL.md) computes full spectral inertia by repeated elimination at a chosen shift. Here the static harmonic mass and second Taylor coefficient are assembled once per untouched descendant history and reused for all proposed edited terminal assignments.

Under the passive common slot/birth stream, each original g3 edge expands into a two-terminal module. For unit conductance and degree mass, the dynamic generalized matrix is D−A−λD. Each module has a static terminal energy matrix K, harmonic extension degree mass H, and second-order response J. If a parent patch is assembled from six such child matrices, define P as the harmonic extension from its two terminals onto all six local vertices. With i indexing its four interior vertices, its reduced matrices satisfy

\[
K'=P^T K P,\quad H'=P^T H P,\quad
J'=P^T J P+(H P)_i^T K_{ii}^{-1}(H P)_i.
\]

The initial unit edge uses K=[[1,−1],[−1,1]], H=I and J=0. The slot recurrence yields the exact static conductance and harmonic mass in exact arithmetic. The second-order matrix is the negative quadratic Taylor coefficient of the dynamic Schur complement. At the old-vertex scale, the smallest positive generalized eigenvalue of Kx=λHx is a Rayleigh upper bound on the full gap. The approximate second-order root is the first positive crossing of the second-lowest eigenvalue of K−λH−λ²J. This truncation requires care near internal Dirichlet poles and is not certified by the observed numerical agreement.

The virtual pre-edit surrogate instead uses one expected substitution per original slot. For each original tag, the frozen REC05 inheritance/innovation/neighbor mix gives an exact conditional D-birth probability for that single choice. The convex combinations of one-step T and D harmonic matrices are assembled on the edited original terminals. This is a fixed one-step surrogate, not the expectation under the full asynchronous future.

## Prediction results

RMSE is measured against the archived g6 log gap ratio after averaging both roots within each independent history. All values use the same archived targets. Exact g3 and old cut forecasts are comparable to the pre-edit virtual model. The real g4/g5 reductions use later untouched observations and form a separate comparison. Exact treated g5 gaps serve as the richer retrospective benchmark.

| Contrast | Exact g3 | Virtual local g3 | Reweighted cuts g5 | Harmonic g4 | Harmonic g5 | Quadratic g5 | Exact treated g5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A4r2 M/S | .18125 | .17741 | .25211 | .11408 | .05777 | .05621 | .05526 |
| A4r2 F/M | .22775 | .23216 | .23204 | .13966 | .09438 | .07705 | .06942 |
| A4r2 F/S | .26527 | .27043 | .31773 | .15803 | .09714 | .07535 | .06450 |
| cut8pilot high/low | .17879 | .18517 | .29467 | .07104 | .05767 | .05231 | .05200 |

For F/S, squared-error difference of harmonic g5 minus reweighted multiple cuts g5 is −.09152 with pointwise 95% history-block interval [−.14180, −.05775]. For quadratic g5 it is −.09528 [−.14569, −.06145]. Across every contrast, both models reduce point error substantially relative to the earlier cut library at the same untouched g5 information time. The 20,000-resample pointwise comparisons and separate root-balanced losses are in [summary.json](summary.json). No family-wise confirmatory conclusion follows. The pre-edit local model does not outperform exact g3 on three of the four endpoints, and the uniform and swapped probability controls provide no evidence that the extra local-tag term predicts the eventual ordering.

| Contrast | Actual adverse | Exact g3 caught | Harmonic g5 caught | Quadratic g5 caught | Exact g5 caught |
|---|---:|---:|---:|---:|---:|
| A4r2 M/S | 15 | 4 | 10 | 11 | 11 |
| A4r2 F/M | 19 | 4 | 17 | 17 | 18 |
| A4r2 F/S | 5 | 1 | 4 | 3 | 3 |
| cut8 high/low | 9 | 5 | 8 | 8 | 8 |

Reported signs require log ratios below −1e-12. For F/S the harmonic and quadratic g5 predictors have zero false alarms. The rare-case sensitivity is retrospective, very imprecise and cannot determine the expected true classifier performance. The quadratic model has lower pooled error despite fewer adverse detections, so those two performance targets should remain separate.

## Absolute gap checks and counterexamples

The harmonic g5 gaps are above the archived exact g5 gaps for all 832 edited arms. The quadratic approximation also happens to be above them on this archive. The following relative errors use estimated/exact − 1.

| Cohort / method | Minimum | Median | Maximum | RMS |
|---|---:|---:|---:|---:|
| A4r2 harmonic | .00819 | .03912 | 1.40225 | .10063 |
| A4r2 quadratic | .00014 | .00310 | .85384 | .04057 |
| cut8 harmonic | .01104 | .04965 | .17221 | .06765 |
| cut8 quadratic | .00026 | .00465 | .04056 | .01081 |

A4r2 history 121 root 0 far has quadratic relative error +85.38% and harmonic +140.22%. History 70 root 0 far has +46.17% and +114.32%. The two harmonic coarse slow modes have squared degree-weighted overlap of only .283 and .180 with the corresponding exact g3 slow-mode space. More generally the median overlap is .913 and 102/768 A4r2 arms fall below .5 (8/64 cut8 arms). The minimum separation of the retained harmonic g5 gap is .01668 relative. These changes support inspecting competing spectral modes and eliminated module dynamics, but do not by themselves establish why a specific reversal occurs.

The ablations also caution against using one observable as a proxy for the gap. A4r2 far/short RMSE is .22857 for stiffness-only and .18627 for mass-only, both larger than .09714 with the combined harmonic matrices. Lumping harmonic mass into its row sums gives .09363, a close but uncontrolled empirical approximation. The corresponding absolute g5 gaps are not harmonic Rayleigh bounds because the mass operator has been modified. All ablations and individual predictions are retained in [arms.csv](arms.csv) and summary.json.

## Independent checks

The direct Python recurrence compares terminal conductances to the separate original series/parallel implementation, verifies row sums, total harmonic degree mass and generalized eigen residuals, and validates all 288 untouched g5 edge digests. The 30 independent full edited g5 graphs are three fixed A4r2 histories and three fixed cut8 histories, both roots and all edited arms (18+12). Each is reconstructed with its archival g5 digest. Independent sparse grounded interior solves match K, H and J on two predetermined terminal vectors and the harmonic mode, with maximum relative difference 8.00e−13. One-step T/D checks match analytic resistances, exact grounded harmonic forms and a cubic finite-shift remainder. No g5 or g6 dense N×N matrix is materialized. All 832 results pass. The primary numerical path uses matrices at most 174×174, one BLAS thread, 3 GiB VM and nice priority 10.

The remaining limitation is the second-order truncation when omitted internal modes are slow. A follow-up should bound the first eliminated Dirichlet pole and the Schur-series remainder, then preserve cases where the bound fails. Fresh chronological matched edits should use untouched prefixes, independent full sparse gap checks, and predeclared loss. The pre-edit virtual estimator failed its development decision and is not advanced to a fresh sample.

Reproduce with `bash replay.sh` from this folder. The original run completed in 4m4s under existing production contention. It regenerates and byte-compares the two evidence files in an isolated sibling directory. [SHA256SUMS](SHA256SUMS) includes the frozen inputs and outputs.
