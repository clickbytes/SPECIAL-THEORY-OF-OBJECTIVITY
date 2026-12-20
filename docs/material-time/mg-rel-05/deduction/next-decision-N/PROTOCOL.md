# N01 numerical admissibility and D01 preparation

2026-12-20. Development-only check under Q's NEXT-96 decision tree.
Source base aa0be4ccf9a2e67019d4bded891362b905517b30.
No held-out pool or production write. The archived B0 fixtures and original
reduction errors are regression controls. The following additions are fixed
before executing the new audit.

1. Independently build signed incidence and normalized operators. Compare
   a grounded Moore-Penrose inverse acting on the null complement with two
   negative-shift ordinary sparse eigensolves. For small cases compare
   dense generalized incidence eigenvalues. Check first positive index
   against independent rational inertia on graphs up to 32 vertices using
   endpoints separated from the proposed gap by relative 1e-6. Validate
   degree-weighted null overlap (absolute difference from one below 1e-10),
   null residual (below min(1e-12, 1e-4 gap)), positive-mode residual
   (below min(1e-10, 1e-4 gap)), and relative gap agreement within 1e-7.
   Gap at or below 1e-12 is withheld. For small densely checked graph
   eigenvalue clusters of multiplicity m use the full projector with
   singular values of the basis overlap at least 1-1e-7.
2. Run connected analytic controls: K2, paths of 17 and 129 vertices,
   cycle 24 and 96, star 32 and 128, torus 8×8 and 32×32. Add barbell
   (two 12-cliques joined by an edge) and disconnected cycle control,
   plus isolated vertex control. Synthetic hierarchical mixed graphs
   at g3/g4/g5 with both roots, deterministic construction and degree
   preserving rewires; RNG namespace 0x4e30314e, separate generator and
   edit streams. Retain all failures. B0 root0 base and 10 are independent
   dense checks on archived scratch regeneration.
3. Near-pole values from the original D regression are checked by a
   separately written Fraction symmetric congruence implementation and
   original and guarded v3 kernels. Exact inertia count is an index check
   on small graphs only. Multi-method agreement on larger graphs remains
   numerical evidence, with no rigorous index certificate.
4. D preparation checks fixed synthetic path 17 and star 32, sources
   endpoint/center and vertex 0 vs seeded uniform source, fixed times
   .25,.5,1,2. Compare degree-weighted heat mass radii to squared field
   radii and exact heat evolution. Report synchronized wave velocity
   from exact solution against frozen half-step velocity at dt 1/8 and
   1/16, and the existing synchronized advance method. Check normalizing
   mass before aggregation and preserve quantile and arrival censoring.
   This checks measurement semantics and solver error, not H7 transfer.
5. Resource cap 3 GiB VM, one thread BLAS, low-priority process.
   Deterministic outputs stored separately from runtime/RSS. No solver
   release follows. Larger g8, event-level and H7 transfer remain gated.

## D02 stratified return variance, version 1 (after D01, before D02)
Retrospective three A4r2 histories 1, 33 and 107, both roots, g6.
These are known development controls; 107 is selected because of its prior
dominant error and 1/33 were split-boundary replay controls. No inference
across histories. On the exact archived graph pairs verify equal degrees
and hashes using the existing independent replay. Common-edge distance
to edit endpoints defines strata 0,1,2,3,>=4 (including infinity).
At lazy walk tick 8 the latter stratum has exactly zero difference by the
closed-path bound. Directly evaluate the return difference for all
vertices in the other strata in blocks of at most 32 source columns.
Compute finite-population unbiased means and exact conditional sampling
variance for simple random sample of 8 and stratified allocation 2 per
nonempty near stratum (census if fewer than 2). Use the exact stratum
population weights, no draws from known-zero stratum, and retain actual
draw count. Compare variances, no fitted reallocation. Check three far
vertices directly for each graph pair. This is a feasibility demonstration
of source-distance sampling for a single observable and selected graphs.
