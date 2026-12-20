# Finite-history interval calibration on known identity null

20 December 2026. The published symmetric E2 baseline has 8 paired
histories. Three of its 15 pointwise empirical percentile intervals
for exact-null first, second and fourth moments omit the true analytic
moment (g3 second and g6/g7 fourth). This observation motivates a
synthetic estimator-calibration follow-up, not a change to the original
interval definitions or an E4 hypothesis test.

Use the known identity probability f=1/8, single D root. Simulate 16,000
independent count-only trajectories under the exact discrete urn
transition through g7, using a distinct C++ seed namespace 0x5143414c
and history-index-derived generators. Sample uniform parent index and
independent flip with probability 1/8. Retain magnetization at g3,g5,g7.
Use disjoint contiguous groups of eight histories (2,000 groups) and of
32 histories (500 groups; overlapping the preceding sensitivity groups,
so comparisons are descriptive). For each group and size, evaluate
first, second and fourth empirical moments and Binder; 10,000 bootstrap
resamples as intact whole trajectories. For each size and n, report
pointwise percentile 95% coverage and joint max-absolute-studentized
interval coverage for the three moments, with exact binomial MC
intervals. Binder percentile 95% coverage is separate; undefined
bootstrap denominators surface as missing. Also report observed
bias and standard deviation of each empirical estimator. No E4 outcomes
or held-out histories are accessed. Fixed analytic null moments from
the previous recurrence are the target. No new threshold is selected.
Use compact multinomial count matrices and batch processing to conserve
memory. One thread, 3 GiB VM, nice 10. Preserve raw synthetic counts
and deterministic replay. This checks finite-history interval
calibration under one known null, not general statistical validity.
