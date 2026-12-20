# E7 synthetic diagnostic addendum

Analysis-only helpers and tests check the numerical issues raised in the independent E7 review. They use small caller-supplied synthetic graphs only and do not change `scaling.py` or any release-pinned code.

## Leapfrog invariant and synchronized energy

`e7_synthetic_diagnostics.leapfrog_trace` reproduces the deployed second-order recurrence and checks its half-step invariant

`I[n+1/2] = ||(u[n+1] - u[n])/dt||² + κ u[n+1]ᵀ L u[n]`.

For K2, this invariant varies by less than `7e-15` over the full trace for κ={0.5, 1, 2} and dt={0.125, 0.0625}. The addendum separately centers velocity at integer times using `(u[n+1] - u[n-1])/(2dt)` and compares the resulting physical energy to the exact eigen-solution. Maximum relative energy errors at dt 0.125 / 0.0625 are:

| κ | dt 0.125 | dt 0.0625 |
| ---: | ---: | ---: |
| 0.5 | 0.004086 | 0.001022 |
| 1.0 | 0.008168 | 0.002044 |
| 2.0 | 0.016258 | 0.004086 |

The roughly fourfold reduction on halving dt is consistent with second-order convergence on this small control. The original source output's mixed-time energy remains a distinct diagnostic and is not relabeled by this addendum.

## Front and source fixtures

A synthetic five-vertex path tests a threshold of 0.2. It reports arrivals at intervals `[0,0]`, `(0,1]`, `(1,2]`, and two vertices right-censored at time 2. Shortest-path front radii are `[0,1,2]`; below-threshold squared-amplitude tails are retained. Fixed log-log fixtures recover slopes 1, 0.5 and 0.75, while fewer than four valid points remain `UNRESOLVED`.

On a path with ten vertices, the existing source policy chooses vertex 0 as its “uniform” impulse source; vertex 0 is also an endpoint/peripheral source. The exact all-vertex mean-distance center is vertex 4 (with vertex 5 tied). The comparison helper also reports a deterministic seed-based source sample. This documents that “uniform source” is not a uniform-source ensemble under the current API. The exact all-pairs source comparison is capped at N≤512 and is only for synthetic calibration.

## Reproduction and limits

Run `pytest -q docs/material-time/mg-rel-05/tests/test_e7_synthetic_diagnostics.py` (4 passed). Tests cover the discrete invariant, synchronized energy versus exact K2, wave arrival intervals and censoring, shortest-path radii/tails, slope fixtures and source-selection alternatives. They do not establish numerical tolerances for campaign graphs, a causal front speed, or agreement with ancestral-genealogy distance. Event-level growing propagation remains outside this addendum.

`scaling.py` SHA256 `aacf161eb1c44f1cf2a88f0f2799c82d5bbb2e6850b1130f4d95203ebae12020`.
