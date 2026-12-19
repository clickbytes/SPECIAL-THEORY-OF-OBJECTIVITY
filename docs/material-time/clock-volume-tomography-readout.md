# MG10 — volume and path-specific clock calibration

2026-12-19 · DERIVED / COMPUTED synthetic identifiability control. [Protocol](clock-volume-tomography-protocol.md) · [Code](clock_volume_tomography.py) · [Results](clock-volume-tomography-results.json). The prior MG02 evidence establishes conformal-density ambiguity; this continuation specifies which finite observations remove local degeneracies in a stipulated chart and process model. It introduces no physical clock or measured departure from relativity.

## Results

| Design | Exact Jacobian rank / parameters |
|---|---:|
| Volume counts, unknown density field | 6/12 |
| Volume counts, independently known density | 6/6 |
| Whole parallel clock paths, known gain | 3/6 |
| Segmented parallel clock paths, known gain | 6/6 |
| Segmented clocks, common unknown gain | 6/7 |
| Joint counts + segmented clocks, free density/common gain | 12/13 |
| Same joint design + independent gain anchor | 13/13 |
| Same joint design + independent density normalization | 13/13 |
| Joint design, three unknown interval gains | 12/15 |
| Three gains independently calibrated | 15/15 |

All ten predeclared rank predictions passed, with exact symbolic nullspace verification. In the whole parallel path design the time-only linear/quadratic modes and time×space mode integrate to zero. Segmented paths expose those directions, but a common gain is still exactly degenerate with a constant conformal scale. Three independent time-block gains introduce three local Jacobian null directions. This last result is at the reference θ=η=0; it is not asserted as a global nonlinear equivalence with arbitrary preexisting time-space variation.

The common-scale null is exact at finite amplitudes: θ0→θ0+δ, η0→η0−2δ, g→g−δ preserve both Poisson intensity and clock observation. For δ=.1, maximum volume log discrepancy 0, maximum clock log discrepancy 3.93e−16; corresponding independent gain/density calibration changes by −.1/−.2. A nonconstant perturbation of θ with compensating η keeps counts identical and changes selected calibrated log clock readouts by .03340435. Gauss–Legendre integration orders 16 and 32 agree to 6.32e−16. The exact off-path perturbation chosen in protocol has value 1/82944 at t=1/2,x=1/3 and is zero on all three observed paths. General finite compact piecewise-smooth path images leave unobserved open regions in dimension ≥2, where metric changes can be hidden from the observed paths and counts by compensating density. A finite polynomial parametrization can be locally identified with suitable anchors while a general conformal field still has an infinite-dimensional ambiguity.

**Decision:** a known coordinate/path chart, clock response model, independently calibrated input density or clock gain, and sufficiently diverse path observations can make a finite conformal parameter model identifiable locally. Causal order and uncalibrated event counts alone cannot determine scale. The empirical two-speed acquisition gate remains blocked by missing calibrated trajectories, loss and detector controls. We have not assigned the computational update index a physical clock.

## Reproduction and scope

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 120 python clock_volume_tomography.py > /tmp/clock-volume-tomography-replay.json
cmp clock-volume-tomography-results.json /tmp/clock-volume-tomography-replay.json
```

Two local runs and an independent reviewer replay matched byte-for-byte; exact symbolic rank and nonlinear calibration controls passed. Protocol SHA `63dca3d87470c5908130a10b37e1e7e431d34df04b6c1e7b8c16182428f1d369`; code `b5b2085ffe34ff2f812828f46b59077ed61cb66eac40b5e08a22143df9213d78`; JSON `c5f0afe5d6fb7ad713345546cc0e81ffd676fc9a0b20f7ebb3552755a17dc082`. Singular values in data use normalized columns and unit noise as a sensitivity diagnostic, without real experimental covariance. No measured scale or physical clock relation follows.
