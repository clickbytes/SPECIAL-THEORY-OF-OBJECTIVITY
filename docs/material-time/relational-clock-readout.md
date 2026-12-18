# MIDDLEGROUND / Objectivity — order, scale and clocks

2026-12-18 · Exploratory mathematical and computational checkpoint. No new empirical result, theory release, or accepted proof status. Related to HRCM's binding question and D3 clock-rate/causality separation, and STO's conformal-class/scale correspondence. MIDDLEGROUND is used here as a research direction, not a separate confirmed theory or GitHub repository.

[Protocol](relational-clock-protocol.md) and [addendum](relational-clock-addendum.md) were committed before their respective new computations. [Core Python](relational_clock.py), [core JSON](relational-clock-results.json), [controls Python](relational_controls.py), [controls JSON](relational-controls-results.json). Python 3.12.16, NumPy 2.3.5. Run both scripts from this folder, redirect to fresh JSON, compare with the committed files. Both repeated byte-identically in this environment. This is repeatability, not independent code replication. An independent read-only HRCM mathematical reviewer derived the conformal interval and checked the interpretation (see below). Do not count this as an empirical replication.

## 1. Exact identification obstruction

Use c=1 and signature (-,+,...). For any smooth positive Omega, g'=Omega^2 g preserves every causal relation; for the same timelike path, dτ'=Omega dτ. Neither the order nor a fixed finite graph determined only by the order can distinguish these metric assignments. Under standard causal-reconstruction hypotheses, the order determines the conformal class, and calibrated volume fixes its factor. In dimension d, dV'=Omega^d dV. A Poisson process of intensity λ=ρ dV has exactly the same law under (g,ρ) -> (Omega^2 g,ρ Omega^(-d)); this holds for all order statistics, not just means. A calibrated, independently fixed physical volume density is an extra assumption. Unknown uniform density leaves at least an overall scale ambiguity; unknown spatial density permits the full compensation.

Physical clock comparison must also distinguish a change of representation from a different physical model. With ν'=ν/Omega the local clock cycle count dN=νdτ is unchanged. For example, a physical metric changed while masses are held fixed and a representation change in which all dimensional standards transform are different comparisons. Identical predictions under a representation change give no new effect to fit. A material-dependent extra coupling must instead predict measurable dimensionless contrasts and respect the established clock and free-fall bounds.

This agrees with HRCM D3-001 through D3-008 and the existing STO causal class + scale separation. It rules out a stronger proposal that bare order or a count of interactions alone gives a particular ideal clock rate. A graph may contain additional matter/volume information and still be useful.

## 2. Calibrated graph reconstruction in 1+1 flat spacetime

For endpoints (0,0) and (1,β), null coordinates u=t+x, w=t−x give independent rectangular coordinates and volume V=(1−β²)/2. With known ρ, N~Poisson(ρV). The longest-chain (LIS) estimator converges after calibration: mean L/(ρV)^(1/2) -> 2. At finite density, however, L has a sizeable bias. An ensemble count estimator is sqrt(2 mean N/ρ), with delta-method SE. It uses known dimension, density, flat diamond law and independent runs, not a single physical clock.

| ρ | β | SR τ | Chain ratio ± SE | Count τ ± SE |
|---:|---:|---:|---:|---:|
| 1,000 | 0.90 | .435890 | .406305 ± .003860 | .436406 ± .001568 |
| 10,000 | 0.90 | .435890 | .419584 ± .001687 | .436484 ± .000531 |
| 100,000 | 0.90 | .435890 | .430123 ± .000785 | .435894 ± .000157 |
| 1,000 | 0.99 | .141067 | .105034 ± .002295 | .143631 ± .001492 |
| 10,000 | 0.99 | .141067 | .123084 ± .001015 | .141007 ± .000511 |
| 100,000 | 0.99 | .141067 | .133198 ± .000468 | .141293 ± .000161 |

All 12 count estimates were within two estimated sampling SE of the supplied geometry; this one repeatable run is not a coverage study. At 0.99c and ρ=100,000 the chain ratio still has a relative bias of −5.58%. These errors cannot be called physical deviations from relativity. The geometry was supplied to generate the graph.

## 3. The same causal graph can hide different clock rates

Consider ds²=e^(2ax)(−dt²+dx²), a=.4. This metric is flat (Rindler coordinates); fixed-x worldlines are accelerated. Set R=e^(ax)/a, X=R cosh(at), U=R sinh(at). A stationary coordinate clock traverses τ_stat=e^(ax)T. Its endpoint interval has
V=e^(2ax)(cosh(aT)−1)/a²,
and maximal timelike separation τ_geo=sqrt(2V)=2e^(ax)sinh(aT/2)/a.
Thus τ_geo/τ_stat=sinh(aT/2)/(aT/2)>1. The equality of the x=1/x=0 ratios for identical T hides the distinction between stationary and geodesic clocks.

| T | τ_geo/τ_stat−1 (%) | Ratio with fixed ρ ± SE | Ratio with compensating ρ(x) ± SE |
|---:|---:|---:|---:|
| 1 | .668001 | 1.491841 ± .000063 | 1.000001 ± .000050 |
| .5 | .166750 | 1.491976 ± .000126 | 1.000000 ± .000100 |
| .25 | .041672 | 1.491523 ± .000255 | 1.000111 ± .000200 |
| .125 | .010417 | 1.491468 ± .000512 | .999946 ± .000399 |

Expected fixed-density ratio exp(.4)=1.491824698; compensated expectation 1. The second model has the flat point-process law despite the conformal metric. These are models with different supplied intensity conventions, not a new redshift test. The independent reviewer derived V by integration over the diamond and checked the transformation, all analytic ratios and the path distinction. At T=1, stationary τ=(1,1.491824698), maximal τ=(1.006680013,1.501790106) for x=(0,1). The difference is acceleration/path dependence, not curved spacetime.

A useful planning caution: if two independent equal counts N are the only measurement of a ratio sqrt(N1/N0), its fractional SE is about 1/sqrt(2N). Earth's weak-field ideal fractional shift gh/c² is about 1.09e−16 for 1 m or 1.09e−19 for 1 mm. A naive independent Poisson-count method would need ~4.2e31 or ~4.2e37 counts per cell for signal-to-noise one. This is a toy estimator cost, not a bound on atomic-clock performance or a prediction of physical sprinkling.

## 4. Endpoint versus trajectory clock

For the twin fixture, maximal endpoint τ=1; prescribed two-leg path via (.5,.4) has τ=.6. Longest-chain endpoint reconstruction cannot distinguish paths between those endpoints. Summing estimated interval lengths along supplied timelike waypoints approximates the desired path in an appropriate double limit. At fixed density, adding smaller segments can make the estimate worse.

| ρ | Segments | Chain ratio ± SE | Sum of count-estimated durations ± SE |
|---:|---:|---:|---:|
| 1,000 | 2 | .526452 ± .004481 | .602392 ± .002204 |
| 1,000 | 8 | .364533 ± .004971 | .606866 ± .004418 |
| 10,000 | 8 | .477236 ± .002291 | .598644 ± .001453 |
| 100,000 | 2 | .582480 ± .000883 | .600029 ± .000225 |
| 100,000 | 8 | .540906 ± .001090 | .599865 ± .000446 |

All 9 count-mean estimates lie within two SE of .6. These compare independent ensembles with known boost/volume, not event-wise biological ageing or proof of a universal clock. In 2D the mesh length must remain large relative to ρ^(-1/2) while tending to zero. A longest chain is a geodesic estimator, not the elapsed time along any arbitrary physical history. This distinction must be maintained in any causal-state implementation.

## 5. Dimension and Lorentz controls

For half a million independent pairs in each supplied d-dimensional flat diamond, use the known Myrheim–Meyer comparable-pair relation. Each pair is an independent draw, so binomial SE applies here (not to all pairs of one finite graph).

| Supplied d | Measured r ± SE | Expected r | Inferred d |
|---:|---:|---:|---:|
| 2 | .499552 ± .000707 | .500000 | 2.001195 |
| 3 | .227512 ± .000593 | .228571 | 3.005742 |
| 4 | .100228 ± .000425 | .100000 | 3.997294 |
| 5 | .043062 ± .000287 | .042624 | 4.988146 |

Nearest integer dimension correct in all four cases. A graph consisting of two disconnected total orders of 5,000 nodes each nevertheless has r=.499949995, close to the dimension-2 value. Its within-chain subintervals are total orders. One scalar density statistic cannot establish manifold-likeness. Need local/nested intervals, additional order invariants, topology and held-out predictions.

The 250-node null-coordinate cloud had zero changes in all 62,500 ordered matrix entries for each of five boosts (η=−2,−1,0,1,2). But a freshly generated half-offset null lattice with invariant rectangle area 1 and coordinate spacing .1 gave counts [74,108,100,108,74]. Boosting a fixed graph is distinct from generating new graphs under a coordinate-dependent rule. A homogeneous volume-sprinkling process avoids this particular fixed-grid artifact; no local Lorentz-invariant matter dynamics was derived. In particular the previously documented HRCM D1-127 exclusion for its frozen local walk family is not overturned.

## 6. Quantum and material clocks

A two-level pure state with gap E=1 (hbar=1) and excited population p has fidelity F=1−4p(1−p) sin²(τ/2) to its initial state. Pure-state trace distance is sqrt(1−F); Fubini–Study path length is τ sqrt(p(1−p)). For p=0 or 1 all distinguishability/path rates vanish even with nonzero τ; for p=.5 at τ=2π the endpoint is identical but accumulated projective length is π. Thus neither net state change nor event count is universally proportional to τ. A usable clock needs a preparation, observable, phase/rate reference, bandwidth and possibly a memory counting cycles.

The pure Bell clock-system state (|00>+|11>)/sqrt(2) and the equal mixture of |00>,|11> have identical computational-basis conditional readings and joint classical counts; their trace distance is 0.5 and coherence differs by 0.5. Consequently a single classical record graph is insufficient to reconstruct quantum dynamics. This does not decide the interpretation of QM. Conditional relational time (Page–Wootters) provides a relevant established formalism; a clock choice and Hamiltonian/constraint remain necessary.

## 7. Operational identifiability — link to Material Time and HRCM #50

Let y_A=h+δ/2+c+g/2, y_B=h−δ/2+c−g/2 be changes in log process rates relative to baseline. h is a shared physical response, δ the differential physical response, c a common calibration change and g differential calibration. Rank of the two-row design is 2 of 4. Null vectors (1,0,−1,0) and (0,1,0,−1) are exact. Adding only common or differential calibration increases rank to 3; both calibrations give 4. Thus a shared change cannot be inferred from ratios, and a differential calibration can mimic a physical contrast. Independent trajectory/rest references and differential detector calibrations are required. The four-cell experimental data gate in the existing evidence matrix remains closed. Nothing here changes the estimate of SR universality from physical data.

A possible covariant research alternative is a dimensionless local scalar χ with specified dynamics and process response d ln ν_i/dχ=q_i. First-order log-clock ratio responds to (q_A−q_B)Δχ. A universal q cannot be isolated by that ratio. This is a parameterization, not a physical field or a fitted discovery; require field action, source, stress-energy, calibration, equivalence-principle constraints and out-of-sample prediction before adopting it. A speed-only intrinsic response requires explicit reference structure if it is to break local Lorentz symmetry.

## 8. Verdict and next cuts

| Claim | Disposition |
|---|---|
| Bare causal order determines unique proper clock rate | Excluded by conformal counterexample |
| Event count with unknown spatial physical density determines metric | Excluded by exact intensity degeneracy |
| Order + calibrated volume reconstructs known Lorentz geometry | Supported in finite idealized fixtures, mathematical precedent |
| Endpoint graph distance equals arbitrary clock history | Excluded by accelerated/twin paths |
| One ordering fraction determines dimension and geometry without context | Excluded by two-chain counterexample |
| Axis-fixed lattice reproduces boost-invariant ensemble merely from causal ordering | Excluded for tested regeneration rule |
| Classical clock correlations determine full quantum state | Excluded by coherence counterexample |
| Common or differential rate correction identifiable from two rates without calibration | Excluded by rank |
| An underlying binding dynamics can produce causal class, dimension, scale and universal clocks | Open; no independent derivation |
| Biological processes exempt from relativistic elapsed time | No evidence; distinguish elapsed time and age/state |

Next: test a declared generative causal process without a supplied Minkowski metric. Define its quantum amplitudes/dynamics and a metric-independent volume observable. Test multiple independent geometry invariants and nuisance-matched controls before selecting a candidate, preserve negative outcomes. An emergent metric must pass Lorentz symmetry, correct continuum dispersion for more than one mass, stress-energy conservation, redshift across vacuum, accelerated clocks, and quantum interference. Do not equate Poisson noise with observed clock noise; no parameter fitted to reproduce Lorentz factor counts as an independent derivation.

## References and scope

- S. Surya, *The causal set approach to quantum gravity*, Living Rev Relativ 22, 5 (2019), [DOI](https://doi.org/10.1007/s41114-019-0023-1), targeted full-text sections on dimension, Lorentz invariance and longest chains read. Longest chain, order-volume reconstruction and dimension estimator are known concepts.
- D. Malament, *The class of continuous timelike curves determines the topology of spacetime* (1977), theorem scope read via causal-set literature; direct primary paper not reviewed in this checkpoint.
- D. Page and W. Wootters, *Evolution without evolution: Dynamics described by stationary observables* (1983), [DOI](https://doi.org/10.1103/PhysRevD.27.2885), abstract and extracts read.
- R. H. Dicke, *Mach’s Principle and Invariance under Transformation of Units* (1962), [DOI](https://doi.org/10.1103/PhysRev.125.2163), extract; local correspondence uses this known representation freedom.
- Existing [Material Time index](../material-time.md), [HRCM hypothesis](https://github.com/clickbytes/time-matters/blob/main/HYPOTHESIS.md), [HRCM issue #50](https://github.com/clickbytes/time-matters/issues/50), [Objectivity finite-interval note](https://github.com/clickbytes/objectivity/blob/main/docs/material-time.md).

Scope: STO owns the new source checkpoint. General Objectivity and HRCM receive only the directly relevant geometric and clock-calibration conclusions. The paradox and mass-composition projects have no new adjudicated experimental anomaly or new composition-specific measurement from this iteration. SIRA, AVED, SEED and all projects outside the established exact allowlist are read-only references. No new repository, submodule change, claim promotion, release, or thesis progress change.
