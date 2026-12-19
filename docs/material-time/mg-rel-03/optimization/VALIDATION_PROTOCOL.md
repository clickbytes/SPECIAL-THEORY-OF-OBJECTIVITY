# Optional FP64 recurrence optimization — equivalence controls

Freeze before reviewing full-cell comparisons (initial one-probe feasibility check already recorded: g7 lineage 512 steps, 1.88x faster with absolute P/K discrepancy below 4e-13).

- Compare archived g7 history 101 lineage baseline, g7 history 101 lineage matched random, and g6 history 101 shuffle baseline (also g6 lineage baseline). All use exactly the original graph, normalized Laplacian, seed streams, probes, time grid, orders, estimators and convergence masks.
- Acceptance requires the four nominal/robust/nested/split masks to match exactly at every completed nested stage, stage counts identical, and the plateau octaves/start/end identical. Median dimension, P, ds, slope and recorded uncertainties in lower/higher and probe halves must differ by <1e-7 absolute. Ritz minimum assertion remains unchanged. No scientific threshold is adjusted.
- gcc builds a separate C implementation of the CSR recurrence: `gcc -O3 -march=native -ffp-contract=off -shared -fPIC fused.c -lm -o fused.so`. No fast-math, FP64 arrays throughout. Binary is generated locally and excluded from commit. Nested refinement reuses the 512 recurrence state (same initial probe) rather than repeating the prefix. All Gaussian quadrature extraction uses original scipy.linalg.eigh_tridiagonal and all postprocessing uses original estimators.
- The dot-product reduction uses four partial sums and has ordinary reassociation roundoff. Equivalence is numerical, not bitwise. If acceptance is not met, retain the original recurrence for the scientific job.

## Recovery experiment — exact NumPy/SciPy prefix reuse

After the fused C recurrence failed the frozen full-grid criterion, retain the original recurrence operations verbatim and permit only caching the per-probe Lanczos state. Apply the same frozen criteria to the g6 shuffle, g7 random and g7 lineage cases. Record peak discrepancies for the entire grid, including tails. This is a separate candidate; the failed evidence remains unchanged.

Include the original g6 pure-T cell as an additional independent structural control for the prefix-only candidate. The original exact-zero residual assertion remains in the normal spectral job entry point.
