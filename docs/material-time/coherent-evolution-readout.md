# MIDDLEGROUND — closed coherent evolution depends on initial coherence

2026-12-19 · **COMPUTED / CONDITIONAL.** Parent [coherent-selection protocol](coherent-selection-protocol.md). [Frozen evolution protocol](coherent-evolution-protocol.md), [implementation](coherent_evolution.py), [complete results](coherent-evolution-results.json). Source revision `f958ecc3deb1ab7de682359d01733fb88bff01ce` plus the current local coherent-selection packet.

## Decision

Finite closed-system graph probabilities depend strongly on initial coherence even when graph-basis populations agree exactly. In 37 of 40 preparation pairs the maximum sampled graph-class total variation exceeds the frozen threshold 0.001. The three null rows are the stipulated H_L uniform stationary control at b=K=0: n=6 uniform and Gibbs coincide, and n=8 uniform. This establishes finite-time preparation dependence of two already stipulated Hamiltonians. It does not establish a preferred physical geometry, dissipation or generic convergence toward a ground state. The measured evolution parameter is dimensionless.

## Exact finite system and controls

We reused the local path switch and graph-spin Hamiltonians from the parent packet. For n=6 graph-only, propagate every one of 70 connected labelled cubic graphs in a full dense basis, two graph isomorphism classes. For n=8 joint graph/spin, all 19,320 labelled connected cubic graphs and 256 spin states per graph give 4,945,920 labelled states; the normalized simultaneous-permutation invariant orbit basis has 247 states and five graph classes. The uniform coherent pure state has full labelled amplitudes 1/√d; orbit amplitudes are √(orbit_size/d). The full labelled maximally mixed I/d is unchanged exactly because it commutes with H, and graph/orbit diagonal populations are obtained analytically using labelled multiplicities. A uniform mixture over the 247 orbit vectors would be a different initial state, so we did not substitute it for I/d.

For n=6 the Gibbs-amplitude pure vector has components √p_i, with p_i ∝ exp(bF_i). The full diagonal density matrix diag(p) with the same populations is evolved by U(t) diag(p) U†. This diagonal preparation is a classical Gibbs population of V, not a Gibbs state of H. We evaluate H_L and H_A on the frozen grid b=0,.25,1,4, K=-1,0,1 for joint, K=0 for graph-only, and t=0,.1,.25,.5,1,2,4,8. Mixtures with coherent fraction η=.5 are exact convex midpoint populations. All full-vs-orbit pure controls (n=6 uniform and Gibbs) and n=8 K=0 graph-only factorization controls pass.

## Measured differences

Entries are maximum graph-class TV over frozen times, pure versus equal-population incoherent preparation. There are no sampled uncertainties, because all enumerations are exact for the finite state spaces and evolution uses deterministic dense Hermitian diagonalization.

| n=6, b | H_L uniform | H_L Gibbs | H_A uniform | H_A Gibbs |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | .367245 | .367245 |
| .25 | .015799 | .216204 | .323723 | .563110 |
| 1 | .052941 | .326299 | .207370 | .675173 |
| 4 | .126927 | .216259 | .052941 | .344972 |

The n=6 maximum .675173 occurs at H_A,b=1,t=1 for Gibbs-amplitude versus Gibbs-diagonal. Both graph classes have mean distance 1.4 and diameter 2. Thus even a very large change in class probability can leave both geometry diagnostics unchanged. Conductance differs; this is a finite class discriminator, not a large-scale geometry.

| n=8, b | H_L K=-1 | H_L K=0 | H_L K=1 | H_A K=-1 | H_A K=0 | H_A K=1 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | .041370 | 0 | .130016 | .465801 | .545791 | .543623 |
| .25 | .049350 | .064904 | .078271 | .502960 | .704718 | .535075 |
| 1 | .195660 | .270897 | .210992 | .609310 | .706649 | .609049 |
| 4 | .659467 | .706660 | .659316 | .535247 | .575001 | .535215 |

The n=8 maximum .706660 occurs at H_L,b=4,K=0,t=4. Across all times the pure-minus-mixed mean distance difference ranges from -0.039801 (H_A,b=.25,K=0,t=8) to +0.022029 (H_L,b=0,K=1,t=.5); diameter differences range from -0.462703 to +0.197546. In particular at the maximal n=8 TV the mean distance increases only 0.000853. These results disallow using class TV alone as a geometry-success gate. The sign of distance change depends on parameters and evaluation time. All per-class probabilities, mean geometry, mean F, M², conductance, energies and convex fractions are retained in the JSON.

## Scope and next discriminator

Unitary evolution U=exp(-itH) conserves trace, energy and spectrum of the density matrix; it also preserves purity. Equal initial populations do not imply equal energy when H has off-diagonal matrix elements. For the uniform coherent versus identity preparation, the initial pure-minus-mixed energy is -20.5714286 at n=6 and -40.8695652 at n=8 for both Hamiltonians and every b,K, because their off-diagonal moves agree on the relevant basis. Gibbs-amplitude pure vs Gibbs-diagonal energy also differs. Hence the observed dependence is on the full initial density matrix, with energy correlated with coherence; it does not isolate a geometric mechanism at fixed energy. A future controlled comparison can freeze a target energy and use other phase/mixed states with the same populations and energy, if such states are available, or compare within a specified energy shell. For real H and real initial density matrices the first probability derivative at t=0 vanishes; initial probability alone still omits coherences affecting the second derivative.

Finite closed unitarity does not implement a dissipative search or thermalization criterion. The equilibrium entropy obstruction at fixed temperature remains valid for the ensembles in its hypotheses; this experiment changes the initial density matrix and uses a different, non-equilibrium question. No derived physical time, preferred dimension, critical scale, causal cone or Lorentz symmetry follows. No new empirical prediction is inferred.

## Reproduction and numerical checks

Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3. Two runs after the complete Gibbs orbit cross-check were byte-identical, 2.887 and 2.949 seconds wall time. One BLAS thread; each run completed within the frozen 300 s budget.

| Check | n=6 maximum residual | n=8 maximum residual |
|---|---:|---:|
| Hermiticity | 0 | 3.56e-15 |
| Trace / norm | 7.55e-15 | 4.56e-15 |
| Energy conservation (including η=.5) | 9.24e-14 | 1.92e-13 |
| Full/orbit or factorization probability | 4.27e-14 | 1.90e-14 |
| Dense unitarity | 4.00e-15 | pure action and norm checked |
| Full eigensystem residual Frobenius | 3.31e-13 | 1.48e-12 |

From `docs/material-time/`:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  timeout 300s python coherent_evolution.py > /tmp/coherent-evolution-results.json
sha256sum coherent-evolution-results.json /tmp/coherent-evolution-results.json
```

- Protocol SHA-256 `edb9393fe304e06f0c90006f215a7ef0646e690925e3680c0a644a15de8d5c49`
- Code SHA-256 `8817436985894b26b6b8f108ec9da7c6f373739512d73baf72c95d6fdf764400`
- Results SHA-256 `4d34facf300accaaa960665a2fcdef25a6353746ed14ccfceea103568337da86`
