# ARC-C3 · Do matched passive edits rescale all eight slow modes?

Exploratory extension, 20 December 2026. [ARC-C2](../continuation/README.md)
already established the first-mode ratio and short-return scores.
Higher modes and subspace overlaps on these continuations have not been
opened. No new histories, growth choices, holdout or production data.
Evaluate every existing g6 passive graph, 32 archived starts × two
roots × two arms, reconstructing slots and births and requiring identical
recorded edge hashes. Q1 and C5 do not depend on this diagnostic.

## Forecast and comparison

On normalized Laplacian L order the nonzero eigenvalues increasingly,
with multiplicity. For k=1..8 use the geometric mean R_k of
lambda_far,k/lambda_local,k over paired roots and histories. The
corresponding wave angular-frequency ratio is sqrt(R_k), since kappa
is fixed. Report these as determined transformations. They are neither
independent evidence nor measurements of long wave returns.

Forecast that the eighth ordered mode shifts less than the first,
R_8/R_1 < 0.90. Evaluate the more general hypothesis of a common
dilation **anchored to the first ratio** against R_k/R_1 in [0.90,1.10]
for every k=2..8. The 10% band is a descriptive effect threshold for
this diagnostic. It asks whether a first-mode prediction stays within
one tenth across the spectrum. No inference about general asymptotic
universality or the existence of other fitted factors. Require all
simultaneous intervals inside the band for agreement. One wholly
outside contradicts the anchored claim. Otherwise unresolved. Ordered
levels need not identify the same eigenfunction across the two arms.

For ranks k=1,2,4,8 compare the span of the first k nonconstant modes
in vertex ID coordinates. Growth preserves labels and degree arrays
between passive arms. The symmetric normalized basis therefore uses
the same measure. Report the mean projection overlap
tr(P_local P_far)/k = ||X_local^T X_far||_F²/k, in [0,1] up to roundoff.
One means identical spans. No per-vector interpretation under ties.
Use 20,000 shared paired history bootstrap rows (PCG64 seed entropy
[0x4e394346,0,8]), averaging roots inside each resampled history. Return
95% marginal and Bonferroni central (1−.05/27) percentile intervals,
nominal 95% family for eight heat factors, eight frequencies, seven
relative factors and four overlaps. Keep this adjustment even if any
overlap is unavailable. No p tests. Conditional scope as in ARC-C2.

## Numerical guards

[Solver](solver.py) uses two shifts and two starting vectors. Solve the
zero level and nine positive levels, keeping the ninth as an exterior
guard. Require zero within 1e−11, positive levels, relative disagreement
<1e−7, relative residual <1e−6, constant projection <1e−6, Gram error
<1e−8 and agreement with ARC-C2's first mode within 1e−7 relative.
Use the first shift for scoring. If a rank boundary has spacing <= the
larger of 1e−6 times the upper eigenvalue and 100 times the sum of
the neighboring absolute residuals in either solve, mark that pair's
overlap unavailable. Suppress its aggregate if any pair is missing.
Internal degeneracies are permitted. Require same-graph cross-solver
overlap within 1e−6 of one whenever clear. Block on failed solver
checks and preserve every failure.

[Benchmark](benchmark.json) verifies analytic cycle-64 multiplicities
and rotation invariance. C2 synthetic g6 took 1.19 seconds for two
shifts, 93,124 KiB VmHWM. Estimate 152 seconds for 128 pairs of solves
before replay and audit. One BLAS thread, 3 GiB VM, allow ten minutes.
Verify the ordered spectra and clear spans independently using the
generalized degree-weighted eigenproblem for history 1 both roots
and arms, and check the statistical aggregation by direct resampling.
