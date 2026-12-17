# R05–R06 exploratory numerical pilot — results

Protocol committed first on this branch as [pilot-protocol.md](pilot-protocol.md). Full runnable [Python](pilot.py), full [JSON results](results.json). Start commit b99a9fdddef84d8fd10b383a2edc5f2a816b30c6. Measured values below are Monte Carlo results, not experimental measurements.

## Results

100,000 draws for each of five noise settings and paired reuse within the four synthetic cases. All 40 estimator/case/setting aggregate comparisons passed the frozen 0.005 tolerance for both rejection and coverage. The independent analytic oracle uses the Gaussian CDF, not the random simulation.

| Independent per-reading log-rate SD | Correct null rejection | Power for 0.01 log differential | False rejection from unmodelled 0.01 differential drift |
|---:|---:|---:|---:|
| 0.0005 | 0.05039 | 1.00000 | 1.00000 |
| 0.001 | 0.05069 | 0.99883 | 0.99883 |
| 0.0025 | 0.04975 | 0.51622 | 0.51622 |
| 0.005 | 0.05044 | 0.17099 | 0.17099 |
| 0.01 | 0.04936 | 0.07895 | 0.07895 |

The shared gain cancels exactly, including the 0.02 injected common change. Counting it as independent overstates the contrast SD by sqrt(26) and impairs detection. The signal and drift columns coincide: rank 2 for 3 parameters, rank 3 after adding an independent drift measurement. Full rank alone is not adequate precision. At the smallest s, actual coverage of the zero physical shift under the unmodelled drift is zero. No statistical method using only these observations can separate the two identical likelihoods.

## Design implications

For equal count precision in four independent exponential-rate datasets, each with N complete independent decays and no censoring or competing hazards, approximate log K SD = 2/sqrt(N). In the small-signal normal approximation, to achieve ~80% power at two-sided alpha .05 for log shift d:

N ≈ [2(1.959964+0.841621)/abs(d)]² per cell.

This is an ideal lower-complexity planning benchmark. At d = 0.01, N ≈ 314,000 per cell; at d = 2.14e-7 (the conditional D1-085 benchmark), N ≈ 6.86e14 per cell. For an EC-vs-beta+ branching-ratio contrast within one parent, conditional binomial sampling instead gives variance ~1/[n1 p1(1-p1)] + 1/[n2 p2(1-p2)] for log odds. For p1=p2=0.5 and equal total events n, n ≈ 8(1.959964+0.841621)²/d² per speed. Charge, hyperfine populations, channel detection, censoring and exposure remain critical. This is a proposed design calculation and is not an observational limit.

For unequal boosts between co-moving channels, a nominal common factor does not perfectly cancel. At fixed beta, d ln(1/gamma)/d beta = -beta/(1-beta²). At beta=.7, a 1e-7 contrast requires differential beta uncertainty below roughly 7.3e-8 (22 m/s) if it consumes the full budget; real allocations must be tighter. Matched paths and state preparation are essential.

## Replay

From repository root:

```sh
OPENBLAS_NUM_THREADS=1 python docs/material-time/pilot.py > /tmp/material-time-results.json
```

Local run: CPython 3.12.16, NumPy 2.3.5, SciPy 1.17.0. All assertions passed. SHA256 pilot.py 8de31b81ef9a441f087871c1a534ad466e83d95b400ce59a5ceed70026155521; results.json 310a5c05c962c0e973887424f6292af8631ba3bb477794218b355ef3af501505 (including final newline). Exact byte replay depends on environment. Independent implementation/review and repository-wide CI remain outstanding. No HARMONY task acceptance or STO postulate changed.
