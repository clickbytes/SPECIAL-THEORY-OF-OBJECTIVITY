# MIDDLEGROUND — held-out spectral persistence under asynchronous edge grammar

2026-12-19 · **COMPUTED / CONDITIONAL.** [Frozen protocol](grammar-spectral-protocol.md), [implementation](grammar_spectral.py), [complete trace data](grammar-spectral-results.json). Parent source revision f958ecc3 and [growth grammar experiment](relational-growth-grammar-protocol.md). No change of rule, generation schedule, plateau criterion or prior terminal-exponent decision.

## Decision

The asynchronous D and T grammars produce persistent finite normalized-Laplacian spectral-dimension plateaux on independently seeded growth histories. At n=37326, two independently validated D histories show 9.125 octaves each and two independently validated T histories 7.25 octaves each. These intervals pass the existing plateau thresholds, a two-SE uncertainty screen, nested Lanczos order checks and split-probe agreement. This supports a finite spectral-persistence claim about the stipulated rule, but not a generated continuum geometry, physical diffusion, universal dimension or causal cone. Low-mode participation and bridge cuts in these graphs expose different possible mechanisms, including localized traps and hierarchical bottlenecks. Three of the eight n=1038 trajectories fail predeclared exact-validation controls and their larger runs are gated; no missing data are interpreted as a negative result about the underlying graph itself.

## Method

The graph grows from the connected two-terminal initial edge via the existing two-terminal D diamond or T dangling-cycle gadget. D,T each replace one edge by six edges and add four vertices. Synchronous substitution and uniform-asynchronous edge selection are taken from the parent rule without modification. Three independent held-out replicates per asynchronous rule use IDs 12,13,14, after the parent experiment's twelve replicates 0–11. The exact matched vertex sequence is 1038,6222,37326 at g=4,5,6. The growth seed convention is unchanged.

Compute L=I−D^{-1/2} A D^{-1/2}. For connected graph, u_i=√degree_i/√Σdegree is the normalized zero mode. Each Rademacher vector z is projected to z⊥=z−u(uᵀz); the return trace estimate is `1/n + mean(z⊥ᵀ exp(−tL) z⊥)/n`. The corresponding L exp trace has zero-mode contribution zero. Reprojection during each Lanczos recurrence prevents artificial zero-mode contamination. Use 32 probes, independent halves 16+16 and nested orders 128/256. Gaussian quadrature evaluates each of the 209 frozen t points. The nonlinear estimate d_s=2t·tr(L exp(−tL))/tr(exp(−tL)) and its grid-logarithmic slope use delete-one-probe jackknife SEs; the ordinary SE is used for heat return. Probe uncertainty is conditional on the particular graph realization and is distinct from across-growth-history variation. There is no exact large-spectrum reference. Nested order agreement is a convergence check, not a rigorous bound on the remaining quadrature error.

The parent nominal mask is d_s≥.8, |d ln d_s/d ln t|≤.15 and P≥10/n. Separately require the two-SE envelope inside these limits, nested 128/256 agreement and split-probe agreement. Their intersection defines the validated finite plateau diagnostic. The pointwise uncertainty procedure is not a simultaneous confidence band. Report the full traces, masks, and exact n=1038 controls instead of estimating larger sizes from plateau length alone.

## Results

Each row lists **exact / nominal / validated** plateau duration in octaves at n1038, followed by nominal/validated duration at larger n. Gated rows did not run at the larger sizes. The exact spectrum is only available at n1038.

| Model / schedule | Replicate | n1038 exact / nom / val | Exact gate | n6222 nom / val | n37326 nom / val |
|---|---:|---|---|---|---|
| D sync | 0 | .75 / .875 / .625 | FAIL (slope) | gated | gated |
| D async | 12 | 5.625 / 5.5 / 4.5 | pass | 9.125 / 8.875 | 11.625 / 9.125 |
| D async | 13 | 5.5 / 5.5 / 5.125 | pass | 9.375 / 8.375 | 11.5 / 9.125 |
| D async | 14 | 5.5 / 5.375 / 3.125 | FAIL (slope) | gated | gated |
| T sync | 0 | .375 / .375 / .375 | pass | .375 / .375 | .375 / .375 |
| T async | 12 | 4.25 / 4.125 / 3.75 | pass | 7.5 / 7.125 | 9.625 / 7.25 |
| T async | 13 | 3.875 / 4.0 / 1.0 | FAIL (split) | gated | gated |
| T async | 14 | 3.75 / 3.625 / 3.0 | pass | 7.375 / 7.125 | 9.375 / 7.25 |

D sync failed 7 exact-slope pointwise tolerance comparisons; D async 14 failed 2. None of the n1038 reference windows fail heat-return or d_s error comparisons. T async 13 has 10 failed split comparisons inside the exact nominal plateau. No n1038 exact plateau has a nested-order failure. Therefore those three failed validations are retained, despite the favorable exact nominal plateaux of two failed async histories. In the very short T sync intervals, two equal-width candidates may have different medians due to the tie convention; no persistence above the two-octave target is established.

At n37326, the four validated asynchronous intervals have the following median spectral dimensions and endpoints:

| Model | Replicate | Validated octaves | Median d_s | t_start | t_end |
|---|---:|---:|---:|---:|---:|
| D | 12 | 9.125 | 1.3967 | 6.169 | 3444.312 |
| D | 13 | 9.125 | 1.3747 | 6.169 | 3444.312 |
| T | 12 | 7.25 | 1.4901 | 22.627 | 3444.312 |
| T | 14 | 7.25 | 1.4933 | 22.627 | 3444.312 |

**Important resolution limit:** the identical final time is numerical. At the next grid point t≈3756.0 the relative heat estimates differ between Lanczos orders by only ~6e-4, d_s differs by ~.011, but their log-slope differences exceed the frozen .05 convergence limit (.0548–.0591). The robust uncertainty and split masks still pass there, and nP at the preceding endpoint is 59.6–67.9, well above the heat-return cut 10. Consequently the larger nominal durations are unsupported by the nested-order check. A higher-order quadrature experiment with a newly frozen protocol can test extension. Saturation of the currently validated duration is a numerical-resolution statement; it is not evidence that the physical spectral plateau ends at this t.

## Geometric and localization controls

At n1038, exact normalized low-mode projector participation fractions (including all multiplicity of the limiting eigenvalue) for asynchronous D are .779,.788,.779 and asynchronous T .647,.678,.698. Equivalent synchronous values are .904 (D) and .753 (T). These characterize the support of the combined low-spectrum subspace, not a proof of delocalization of every contributing heat-kernel mode. The larger sizes have no corresponding exact low-mode localization measurement.

The n37326 diagnostics are particularly important. The mean geodesic distance is a predeclared 16-source estimate; diameter is a lower bound from sampled and terminal sources. A single bridge cut gives normalized conductance `1/min(volume_left,volume_right)`, an upper bound on global conductance, not a global conductance estimate.

| Model | Replicate | Bridges | Min bridge conductance | Mean geodesic distance | Terminal distance |
|---|---:|---:|---:|---:|---:|
| D async | 12 | 30 | 2.7225e-5 | 196.37 | 328 |
| D async | 13 | 3 | .03226 | 158.06 | 115 |
| T async | 12 | 11701 | 2.2097e-5 | 54.59 | 10 |
| T async | 14 | 11693 | 2.5468e-5 | 61.90 | 9 |
| T sync | 0 | 11712 | 2.1434e-5 | 106.25 | 64 |

Both D graphs and T graphs can support long spectral plateaux with sharply different topological defects. T's many bridges are consistent with the gadget's explicit dangling cyclic traps. D 12 has a deep bridge bottleneck, whereas D 13 has few bridges; D 13 may still contain narrow non-bridge cuts. The long spectral plateau alone cannot establish extended geometry. For comparison, the synchronous terminal distances implied by the supplied substitution gadgets at g=6 are 4096 for D and 64 for T. The much shorter asynchronous terminal distances retain the parent result that the schedules do not reproduce the synchronous exponent. No result here reverses that negative gate. Establishing extended geometry would require independent volume-growth/shape metrics, a stronger cut/conductance and localization analysis over larger sizes, and distinguishing induced hierarchical or trapped dynamics from a homogeneous continuum.

## Verification

All 18 measured rows and six predeclared gated rows are present in JSON. No timeout. The independent replay of the same deterministic implementation took 32.814 s and was byte-identical to the first result. All 32 probes attained order 256 in each measured graph. The maximum normalized exact-zero residual is 1.76e-16, and the minimum observed deflated Ritz eigenvalue is 8.52e-6 (positive). Exact reference spectra and all graph controls were finite. Deterministic probe streams do not replace independent graph realizations. A single numerical-validation failure can gate an otherwise geometrically promising graph; the gate here controls the trace estimator and is not an exclusion of that graph's geometry. The stronger interval may be shorter because of uncertainty rather than physical structure.

From `docs/material-time/` on Python 3.13.5, NumPy 2.2.4 and SciPy 1.15.3:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  timeout 365s python grammar_spectral.py --budget 360 > /tmp/grammar-spectral-results.json
```

- Protocol SHA-256 `4b92e12f7217bb315fa82780362e178da9410e4e0e7b67b22fb57454ce27401c`
- Code SHA-256 `d8b65d6cd9e2cf1a05e5f5d17d08b41585583fcb6c479ed68564402915d650f9`
- Results SHA-256 `bcceb37f8273225de40a638f702a672a43930646c46b83a7836aa1856ff36818`
