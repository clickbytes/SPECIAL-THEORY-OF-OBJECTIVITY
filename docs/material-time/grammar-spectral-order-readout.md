# MIDDLEGROUND — higher-order convergence resolves the spectral truncation limit

2026-12-19 · **COMPUTED / CONDITIONAL.** [Frozen protocol](grammar-spectral-order-protocol.md), [implementation](grammar_spectral_order.py), [complete results](grammar-spectral-order-results.json). Follows [the held-out spectral screen](grammar-spectral-readout.md), using exactly the same four previously validated n=37326 asynchronous graph histories and probe streams. It is a numerical convergence check, not an independent replication or new growth experiment.

## Decision

The earlier identical end time t≈3444 of the four validated plateaux resulted from insufficient nested Lanczos order to resolve the log-slope. With predeclared higher orders 256/512 and 512/1024, all previously validated points survive and all earlier lower-order trace, spectral-dimension, slope and uncertainty arrays reproduce exactly (maximum difference zero). The largest finite validated plateaux extend to 11.125–12.5 octaves for D and 10.375 octaves for T. The final endpoints are controlled by the unchanged robust statistical/finite-return criterion, not failure of the nested-order check. This strengthens the finite spectral-persistence observation while leaving the topology and localization caveats, failed terminal scaling, and geometry-success gate in force.

## Method and results

For each n=37326 graph regenerate the exact same edge-growth trajectory from its prior seed. Use the same normalized Laplacian, zero deflation, 32 Rademacher probes split 16+16, jackknife SEs and identical time grid. The 256/512 stage took 21.485 s, satisfying the frozen ≤45 s second-stage gate and leaving ≥60 s of the 120 s total budget. The optional 512/1024 stage took 53.688 s. All eight order/history rows completed without timeout. All previous robust+convergence+split plateau points survive at the next order (74/74 for D and 59/59 for T in the first stage, then 90/90 D and 75/75 T in the second). Geodesic and bridge diagnostics reproduced exactly from the prior packet. All lower nested orders used the exact same Rademacher stream and agree bit-for-bit in the aggregate arrays.

| Model, replicate | Previous 128/256 validated (octaves) | 256/512 nominal / validated | 512/1024 nominal / validated | Final median d_s |
|---|---:|---|---|---:|
| D 12 | 9.125 | 12.875 / 11.125 | 12.875 / 11.125 | 1.3990 |
| D 13 | 9.125 | 12.625 / 11.125 | 12.625 / 12.500 | 1.4057 |
| T 12 | 7.250 | 10.500 / 9.250 | 10.500 / 10.375 | 1.5487 |
| T 14 | 7.250 | 10.625 / 9.250 | 10.625 / 10.375 | 1.5456 |

At stage one all four intervals reached t=13777.25. At the next grid point t≈15024.19 the nested slope differences .0541–.0619 exceed the frozen .05 tolerance, despite good return and d_s agreement. Stage two resolves this convergence error. Its final valid upper times are:

| Model, replicate | Start t | Final end t | Next point t | Cause of next-point rejection |
|---|---:|---:|---:|---|
| D12 | 6.169 | 13777.25 | 15024.19 | slope upper 2-SE=.15559 > .15 |
| D13 | 6.169 | 35733.76 | 38967.94 | nP lower 2-SE=9.497 < 10; slope upper=.15021 > .15 |
| T12 | 22.627 | 30048.39 | 32768 | nP lower 2-SE=9.608 < 10 |
| T14 | 22.627 | 30048.39 | 32768 | nP lower 2-SE=9.806 < 10 |

At each next point the nominal parent mask, nested convergence and split agreement pass. The highest final next-point absolute slope difference between 512 and 1024 is .001412 (D13), safely below .05. The robust mask fails as shown. Thus raising Lanczos order further cannot by itself justify extending the interval at those points; a separately preregistered stochastic-uncertainty test would address the remaining numerical limitation, whereas finite-return itself limits extrapolation.

## Limits and next step

These four graph realizations were selected by the previous frozen n1038 exact-control gate. No additional growth seeds or graphs were sampled here. The other previous histories remain gated. The estimates are finite, pointwise uncertainty diagnostics rather than exact large-system spectra or a simultaneous confidence band. The asynchronous T plateaux despite thousands of bridge cuts and explicit dangling-cycle gadgets remain a warning against interpreting spectral dimension as a manifold test. D histories differ strongly in available bridge cuts as reported previously. No physical scale, continuum dimension, emergent metric, causality or Lorentz invariance follows. Preserve the observed finite spectral persistence as a positive conditional result and prioritize independent geometric/transport/localization tests of why it occurs, over further same-history order extension once robust statistical limits dominate.

## Reproduction

Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3, one BLAS thread. Actual completion approximately 75.2 s, below the frozen 120 s budget. This is one full higher-order run; lower-order arrays within it exactly reproduce both previous computations. No second full higher-order run was performed.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  timeout 125s python grammar_spectral_order.py --budget 120 > /tmp/grammar-spectral-order-results.json
```

- Protocol SHA-256 `a8ec000e19bf6acda261c824b6fd3171918ba132b74edbf0710d21002d78bad8`
- Code SHA-256 `926df2d6e12e3af84bcd4b8ab94116bf743d528262c3e4423d08a5b297ae8856`
- Results SHA-256 `219c06864406df4ebfbc0b38bc13f4fd756bd3f9c5888d53bc7fd3eef22558b3`
- Input earlier spectral data SHA-256 `bcceb37f8273225de40a638f702a672a43930646c46b83a7836aa1856ff36818`
