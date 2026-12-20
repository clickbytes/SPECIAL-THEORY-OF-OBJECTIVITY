# Independent synthetic comparison of interval candidates

20 December 2026. The first calibration showed undercoverage for fixed
bootstrap-SE max-deviation and percentile intervals at f=1/8, n=8 and
32. Prior to new simulation, fix a distinct seed 0x5143414d and 32,000
independent count-only trajectories through g7 at the same exact f.
Use disjoint n=32 (1,000 groups) and n=64 (500 groups) within each
grouping scheme; cross-n comparisons reuse the population and are
descriptive. Per group simulate 10,000 multinomial whole-history counts.
Compare simultaneous three-moment coverage for g7 m, m², and m⁴ under:

1. existing fixed-bootstrap-SE max-deviation interval at alpha=.05;
2. bootstrap max studentized deviation using the inner resample standard
   error and the actual sample SE for interval width;
3. BCa pointwise per-column intervals with Bonferroni alpha=.05/3,
   jackknife acceleration and clipped finite bias-correction proportions;
4. distribution-free Bonferroni Hoeffding intervals for ranges 2,1,1.

Preserve zero sample/replicate variance, infinite studentized statistics
and invalid BCa adjustments as explicit counts. A zero outer sample SD
with an unstable method is unresolved; retain undefined intervals in the
denominator as failures, do not impute. A zero inner SE with nonzero
deviation produces an infinite studentized statistic, which can lead to
an infinite interval; report this separately. For BCa use order-based
quantiles with the standard jackknife acceleration and explicit adjusted
quantile validation, rather than silently clip an undefined adjustment.
Report joint coverage with exact pointwise 95% MC intervals, individual
coverage, median finite width, and fraction missing/infinite. Hoeffding
provides a finite-sample distribution-free control with potentially very
poor resolution. Do not select or adopt a new confirmatory method solely
from this synthetic case; another independent calibration is needed if
the method will support an actual H-level decision. No E4 pilot or
held-out data are read. Preserve raw counts, seed, code and replay.
