# Objectivity: the General Theory of Objectivity

**Status: a proposal, not a confirmed theory.** Unpublished and not peer reviewed. Every ingredient is known physics; what is proposed is how the pieces are put together. This repository states the proposal, proves what can be proved, and says of everything else whether it is imported, postulated or open.

Author: Paweł Potępa (clickbytes). The research behind it lives in five sibling repositories, pinned here as submodules under [`related/`](related/).

## The principle

> A statement about the world is **objective** exactly when it stays the same under every admissible change of description at once.

Einstein's relativity is this principle for one kind of change, the change of coordinates. The proposal is that there are five, and that they belong together. The exact translation between the two theories, and where it stops (singularities, the Planck regime, quantum states), is in [TRANSLATION.md](TRANSLATION.md).

| # | Change of description | What stays the same | Where it is worked out |
|---|---|---|---|
| 1 | coordinates | intervals, causal order | general relativity |
| 2 | units (a common scale of all masses and lengths) | ratios of masses, of rates, of lengths | time-matters, direction D3 |
| 3 | the reference clock | ratios of rates between processes | time-matters, direction D5 |
| 4 | the labelling of a history | the order of records | time-matters, direction D1 |
| 5 | the renormalisation scale | physical amplitudes; the flow itself | SEED and its fork DESSERT |

Changes 2 and 5 coincide once a regulator is present: a change of units with the regulator held fixed alters v/Λ_QCD (B7). They are listed apart because they are worked out in different projects and because they differ where no regulator is needed (classical physics).

## Relation to general relativity

General relativity is this theory with changes 2 to 5 frozen: G, Λ and every mass ratio held constant (E7). The translation is in [TRANSLATION.md](TRANSLATION.md) and is proved row by row (E1 to E7, with E1b, E1c, E5b and E5c).

- **Exact.** The two theories agree wherever the ratios v/M_Pl and Λ_QCD/M_Pl are constant and Λ is taken as measured. A change of units is then a symmetry of Einstein's equation for any metric (E1 to E1c). A universal variation of scale is, as far as matter can tell, a different metric (E2, Dicke's running units). Proper time is accumulated scale breaking (P1, E3), and a bound clock reads its total mass (E6). A black hole's lifetime, counted in its own ticks, is a pure number fixed by its entropy (E5 to E5c).
- **Different.** Objectivity adds one observable, a composition-dependent variation of scale (O6, bounded by N2 and N5; at equal fractional precision the ²²⁹Th nuclear clock is about 10⁴ times more sensitive to it than an atomic clock). In its global form it adds one equation, Λ = κ⟨T⟩/4, which requires a closed universe (H5, H6).
- **Silent, with one objective bound.** At singularities, values depend on a cutoff (H7, H9, H10), and by change 5 they are not objective until the cutoff is replaced by physics. What does not depend on the cutoff is a bound: the residual Λ stays below the largest value at which the history still recollapses (H11). The same silence holds in the Planck regime, for general quantum states and inside black holes. These are the theory's stated edges, not hidden gaps.

## The central object

One quantity appears in all of it: the **trace of the energy-momentum tensor**, T = T^μ_μ, which measures how far matter is from having no scale of its own.

- For matter at rest, T = −ρc²: the density of rest energy, that is, of Compton ticks (proved, [T1](proofs/trace.py)).
- For radiation and for anything without rest mass, T = 0 (proved, T1, T3).
- For a field, T is exactly its mass term: −m²φ² at conformal coupling (proved, T2).
- In quantum theory T also contains the β-functions (the trace anomaly; derived at one loop in A1 to A3).
- If the space-time average of curvature vanishes, the cosmological constant is Λ = κ⟨T⟩/4 (proved as a conditional, T4). The premise follows in global vacuum-energy sequestering (C1); the local version adds a free constant (C5). Which of the two the theory takes is the open choice of O5. With the global one, space must be closed (H5, H6), the residual Λ is negative for fluids (C3, H7), positive with a light scalar rolling into the singularities and a Planck cutoff (H10), and in either case below 0.42 % of the observed Λ (H8).

## The principle as a selection rule

Read with the notion of absolute structure (a field that is not dynamical, or whose solutions are all locally equivalent): **an objective theory contains no absolute structure except the causal class.** F1 shows that one scale is always locally absolute, so the rule can only concern ratios of scales; F3 counts the ratios that the Standard Model with gravity holds fixed: v/M_Pl and Λ_QCD/M_Pl. The rule asks that they be fields. Its observable consequence is O6, bounded by N2 to N5. Under sequestering half of the rule is met: the overall ratio m/M_Pl becomes a quantity fixed by the whole history, universally, so without any composition-dependent signal (G1 to G3). The ratio left absolute is v/Λ_QCD, the one O6 bounds.

## The postulates

| | Postulate | Standing |
|---|---|---|
| O1 | There are two invariant structures: the causal one (light cones), which matter does not carry, and the breaking of scale T, which matter does carry. | T1 to T3 proved here; that clock rates can be assigned to matter and causal structure cannot is imported from time-matters (D3-001, D3-003) |
| O2 | Time is broken scale: objective duration is the scale breaking accumulated along a history; where T = 0 there is order but no duration carried by matter. | **a theorem for classical point matter** (P1 to P3: ∫(−T) d⁴x = Σ mᵢτᵢ, for any motion). Corrected by A3: above the electroweak transition rest masses vanish but T does not, so the early universe has the quantum clock, not the classical one. Open for fields in a quantum state |
| O3 | Scale is broken from two sources: classically by masses (from the Higgs value v and the strong scale Λ_QCD), and by quantum running (β-functions). | **proved in a one-scale model** (A1, A2): the strong-scale mass is entirely the anomaly term; the Higgs-made mass is the classical term |
| O4 | Foundation: the Higgs self-coupling and its β-function vanish at the Planck scale (F1, F2). | **postulate.** Known from Shaposhnikov and Wetterich 2009. D3 and D4 below say what it gives |
| O5 | Closure: the vacuum curvature is fixed by the history of matter, Λ = κ⟨T⟩/4. | **derived under global sequestering** (C1: ⟨R⟩ = 0 follows); in the local version (C5) it holds only if a free flux constant ΔΛ vanishes, which that version leaves to observation; with O2 it becomes C3: Λ counts the Compton phase of all matter per unit 4-volume, with a minus sign. Sequestering itself (a finite history, a future collapse) is imported, not derived |
| O6 | Observability: time carried by matter can be seen only where scale is broken differently for different kinds of matter. | **proved** in the two-origin model (S1 to S4) |

## What is proved in this repository

`python -m pytest -q` runs all of it and reports the number of tests; needs `numpy`, `scipy`, `sympy`, `pytest`. The bridges to established results, B1 to B7, are in [BRIDGES.md](BRIDGES.md). The dictionary between general relativity and this theory, with its edge cases, is in [TRANSLATION.md](TRANSLATION.md). The order of work is in [PLAN.md](PLAN.md); the self-review is in [REVIEW.md](REVIEW.md).

| Id | Statement | Kind |
|---|---|---|
| S1 | A common change of the two mass scales multiplies every mass by one factor; every ratio is unchanged. | symbolic |
| S2 | For masses m = aΛ + bv, d ln(m_A/m_B) = (f_A − f_B) d ln(v/Λ), f the Higgs-made fraction of the mass. One number, v/Λ, carries everything two kinds of clock can compare. | symbolic |
| S3 | A body whose mass depends on position falls at rest with a = −c² ∂ ln m; two kinds differ by −c² (f_A − f_B) ∂ ln(v/Λ). Clocks and free fall test the same number. | symbolic |
| S4 | The matrix of rates of kinds i under conditions j has minors (a₁b₂ − a₂b₁)(Λ₁v₂ − Λ₂v₁): the kinds share one time exactly when they have one composition or v/Λ is constant. | symbolic |
| T1 | Perfect fluid: trace = −ρ + 3p; −ρ for dust, 0 for radiation. | symbolic |
| T2 | Massive scalar on shell: trace = (6ξ − 1)(∂φ)² + (6ξ − 2)m²φ²; −m²φ² at ξ = 1/6. | symbolic |
| T3 | Maxwell field in n dimensions: trace = (1 − n/4)F²; zero in n = 4. | symbolic |
| T4 | Trace of Einstein's equations: −R + 4Λ = κT; with ⟨R⟩ = 0 assumed, Λ = κ⟨T⟩/4. | symbolic, conditional |
| T5 | The Friedmann equations satisfy T4's identity. | symbolic |
| D1 | Radiation era: t = √(90/(32π³g)) M_Pl/T² = 2.34 × 10⁻⁷ s (GeV/T)² for g = 106.75. | symbolic + arithmetic |
| D2 | With v = 0 Higgs-made masses vanish, and the classical rate left is d ln T/dt = −1/(2t). (A3: the running still breaks scale.) | symbolic |
| D3 | Standard Model alone: λ(M_Pl) = 0 at a top pole mass of 170.97 GeV, where β_λ(M_Pl) = +1.3 × 10⁻⁴; at the measured 172.57 GeV, λ(M_Pl) = −0.0103. | numerical, three loops |
| C1 | Under vacuum-energy sequestering (Kaloper and Padilla 2014, read in full) the premise of T4 is a consequence: the trace of their field equation averages to ⟨R⟩ = 0, and Λ = κ⟨T⟩/4. | symbolic |
| C2 | A constant vacuum energy drops out of the sequestered source exactly. | symbolic |
| C3 | **Ours (the reading).** With P1: Λ_res = −(κħ/4) Φ/V₄, Φ the total Compton phase of all matter in the history and V₄ its 4-volume. For a homogeneous average of fluids, ordinary matter and radiation can only make Λ_res ≤ 0 (known: Avelino 2014); a light scalar rolling into the singularities can make it positive (H10); averaging over collapsing cells instead can give a positive value (Lombriser 2019). | symbolic |
| C4 | **Known (Lombriser 2019, arXiv:1901.08588, read in full; reproduced as a gate: his 81 % with factor ½ is twice ours).** Averaged over the history so far (flat ΛCDM), \|Λ_res\|/Λ_obs = (Ω_m/4Ω_Λ)·t₀/∫a³dt = 0.41. | numerical |
| G1 | In sequestering matter couples to λ²g, so every mass of every kind scales by the same λ; every ratio, v/Λ_QCD included, is independent of λ. | symbolic |
| G2 | Hence λ has no composition-dependent charge: the Eötvös parameter of any pair vanishes identically, and λ escapes N2 to N5. | symbolic |
| G3 | **Ours.** Of the two fixed ratios of F3, sequestering makes the overall one (m/M_Pl) historical and leaves v/Λ_QCD untouched: one absolute ratio is left, exactly the one O6 can see. | symbolic |
| H1 | **Ours.** In flat space a dust history with the residual Λ it produces is never self-consistent: \|Λ\| comes out as twice κ⟨ρ⟩/4 for every Λ. | symbolic |
| H2 | Closed space, dust, Λ → 0 (the cycloid): the ratio is 0, also inconsistent. | numerical |
| H3 | **Known (Avelino 2014, arXiv:1410.4555, read in full), reproduced as a gate for constant w.** With closed space a self-consistent dust history exists: at maximum expansion \|Λ\|/3 = 0.938 k/a²_max (matter term 1.938, curvature −1). Within this theory space must be closed. | numerical |
| H4 | **Ours.** Radiation (T = 0) does not enter ⟨T⟩ but lengthens the history; with a_eq/a_max ≤ 1/3400 it moves u* by 0.09 % (less than 10⁻³ of itself). The closed self-consistent history is insensitive to radiation. | numerical |
| H5 | **Ours; corrects a statement of Kaloper and Padilla 2014.** Flat space, one fluid with −1 < w < 1/3: \|Λ\| / (κ⟨−T⟩/4) = 2(1−w)/(1−3w) > 1 for every Λ (exact, Wallis integrals). No flat history closes on itself; KP 2014 (arXiv:1406.0711, after their eq. 46) assert that one exists for k ≤ 0. | symbolic |
| H6 | **Ours.** Open space (k < 0) with dust: the same ratio is above 2 for every Λ. | numerical |
| C5 | In the local formulation of sequestering (Kaloper, Padilla, Stefanyszyn, Zahariade 2016, read in full) Λ = ⟨T⟩/4 + ΔΛ with ΔΛ = κ²⟨R⟩/4 free. C1 is its case ΔΛ = 0. C3 and H1 to H6 hold in the global version, or in the local one with ΔΛ = 0. | symbolic |
| C6 | **Ours, by the principle.** For any partition of the history into cells, the 4-volume average is the volume-weighted mean of the cell averages, so a partition cannot change Λ = κ⟨T⟩/4. Any other rule, such as the plain mean of cell averages, changes when a cell is split, so it is not objective. A cell-wise Λ that differs from the homogeneous one must come from a different history (an inhomogeneous collapse) or from a constraint imposed cell by cell (the free branch of C5). | symbolic |
| H7 | **Ours (the threshold); the logarithm at w = 1 is noted by Kaloper and Padilla 2014 and by Avelino.** In the global version, a positive residual Λ needs a component with p > ρ/3 that is large at turnaround: in a closed dust history, the share s* = ρ_w/ρ_dust at turnaround above which Λ > 0 is 2.8 (w = 0.4), 0.89 (w = 0.5), 0.20 (w = 0.7), 0.020 (w = 0.9). At w = 1 the average diverges logarithmically (ρa³ ∝ 1/t at the bang); Kaloper and Padilla cut this off at the Planck density, where it is finite but large (see H9). | numerical, symbolic |
| H8 | **Ours, under a stated assumption** (the transient dark energy has decayed before the turnaround, which lies in the future). \|Λ_res\|/Λ_obs < u*(−Ω_K)/Ω_Λ. With Planck 2018 + BAO, Ω_K = 0.0007 ± 0.0019 (eq. 47b), Ω_K ≥ −0.0031 at 2σ, so \|Λ_res\| < 0.42 % of the observed Λ. Within the global choice, essentially all of today's acceleration is the transient. | symbolic, numerical |
| H9 | **Ours, corrected the same day.** In a collapse the kinetic energy of a homogeneous scalar grows as a⁻⁶ and beats dust and any power-law potential, so w → 1 and ∫T a³dt grows like ln(1/a) (exact for kination; numerical for V = m²φ²/2: +0.976 per decade of a). Kaloper and Padilla 2014 already note this logarithm and cut it off at the Planck density. With the cutoff the integral is finite. A scalar that drives the collapse from the turnaround still outweighs all the dust (−4.53 in the example) after about 4 decades, against about 20 available, so the history with Λ_res ≈ 0 is not self-consistent. *Superseded by H10*, which does the full self-consistent solve. | symbolic, numerical |
| H10 | **Ours.** The full self-consistent solve for closed dust plus a light rolling scalar (V = m²φ²/2, m of the order of the curvature scale), with Kaloper and Padilla's Planck cutoff. **A self-consistent history exists, and its residual Λ is positive once the cutoff is high**: Λ_res = −1.70 k/a²_max for a cutoff of 10¹⁰ times the turnaround density, crossing zero near 10²⁶, and +0.884 at 10¹²⁰, almost independent of the field's initial speed. With the mass: +0.96 (m = 0.3), +0.88 (m = 1), about +0.60 (m = 3), negative near −0.5 (m = 10, rough). Only a light scalar reverses the sign of C3. A quartic potential (λφ⁴/4, same V(φ₀)) gives the same pattern: about −1.8 at 10¹⁰ and about +0.97 at 10¹²⁰. So does an exponential one (V₀e^(−φ), λ² = 1 < 6): −2.47 at 10¹⁰, +0.13 at 10¹²⁰, below its recollapse edge at 0.956. So does a second initial state, with four times the potential energy at the turnaround (φ₀ = 0.6): −0.50 and +0.90. The residual becomes logarithmically sensitive to the cutoff. | numerical |
| E1 | A common change of units maps GR solutions to GR solutions with rescaled constants; only dimensionless invariants are objective (Friedmann case, worked through). | symbolic |
| E1b | The same for any metric: a constant rescaling leaves R_μν and G_μν unchanged, so Einstein's equation maps to itself with Λ → Λ/Ω² (checked on a general diagonal 4-metric of two coordinates). | symbolic |
| E1c | E1b for any metric: g'⁻¹ = Ω⁻²g⁻¹ for a general symmetric 4×4 metric, and ∂ commutes with constant Ω, so every Christoffel symbol and hence the Ricci tensor is unchanged. | symbolic |
| E2 | **Known (Dicke 1962, via Faraoni and Nadeau 2007).** A mass varying in space in the same way for every body is, for matter, a metric Ω²g: the matter actions are identical. Only a composition-dependent variation is invisible to every choice of metric (O6). | symbolic |
| E3 | Proper time = Compton phase × ħ/(mc²): an identity, recorded for the dictionary (content in P1). | identity |
| E4 | Every GR solution with constant Λ is a local-sequestering solution with ΔΛ = Λ − κ⟨T⟩/4; the global form is GR plus Λ = κ⟨T⟩/4. | symbolic |
| E5 | A black hole's Hawking lifetime counted in its own Compton ticks is 3840π (M₀/m_Pl)⁴ (photon-only evaporation law, imported): a pure number, the objective form of the lifetime; about 8 × 10¹⁵⁵ for a solar mass. | symbolic |
| E5b | E5 for any emission law dM/dt = −g ħc⁴/(G²M²), g a pure number (species, greybody factors): the lifetime in ticks is (M₀/m_Pl)⁴/(4g). The fourth power and the absence of dimensionful constants do not depend on the emission physics; only the coefficient does. | symbolic |
| E5c | With the Bekenstein–Hawking entropy (imported), S/k_B = 4π(M/m_Pl)², the lifetime in the hole's own ticks is S²/(64π²g); for E5's law, 240 S²/π. A horizon's lifetime and its entropy are one pure number up to a constant. In Planck times the lifetime goes as S^(3/2), which is standard; in the hole's own ticks it goes as S². That is elementary, and one search did not find it stated; it is not called new. | symbolic |
| E6 | **Known (von Laue 1911).** For a stationary closed system the stresses integrate to zero (T^ij is a total divergence when ∂ₖT^ik = 0), so ∫(−T)d³x = Mc² with M the total mass, binding included: a bound clock reads its whole mass. | symbolic |
| E6b | **E6 for a quantum bound state** (non-relativistic hydrogen, energy eigenstates). The stresses integrate to 2⟨K⟩ + ⟨V⟩ = 0, which is the quantum virial theorem (known); checked on four explicit wave functions. So a hydrogen atom's clock reads its whole mass, binding included. Relativistic corrections: E6d. Not covered: radiative corrections and the proton. | symbolic |
| E6c | **E6's condition is isolation.** Radiation in a periodic box is stationary, but its stresses integrate to ρV, not zero, because von Laue's argument needs a vanishing flux through a boundary. Its −T integrates to zero: the box of light reads no mass, in agreement with P3. | symbolic |
| E6d | **The relativistic bound clock.** For the Dirac electron in a Coulomb field (ground state; nucleus external, QED trace anomaly left out), the ticks m⟨β⟩ equal the energy E = m√(1 − (Zα)²) exactly, to all orders in Zα. E6b is its non-relativistic limit. Known as the relativistic virial theorem of the Dirac–Coulomb problem. | symbolic |
| E7 | GR is the frozen sector. By S2 every clock ratio drifts as (f_A − f_B) d ln(v/Λ_QCD), so all clock ratios are constant exactly when v/Λ_QCD is frozen. The two ratios of F3 are invariant under change 2, so freezing them is objective, not a choice of units. | symbolic |
| H11 | **Ours.** What is objective at the singular ends, by change 5: H10's residual rises with ln(cutoff) (+0.884 at 10¹²⁰, +0.916 at 10²⁴⁰) but stays below the largest Λ for which the history still recollapses (0.985 in the example). The bound Λ_res < Λ_edge does not depend on the cutoff; the value does. | numerical |
| H12 | **The cutoff replaced by physics, in one model.** With the effective bounce H² = (ρ/3)(1 − ρ/ρ_c) (loop quantum cosmology, imported), kination through the bounce contributes exactly what a hard cutoff at 4ρ_c contributes, up to O(ρ/ρ_c). So H10 and H11 hold with ρ_cut = 4ρ_c, and the cutoff becomes a physical density. Open: a repeating bounce makes the total 4-volume infinite, which the global form does not allow. | symbolic |
| H13 | **Ours, numerical.** Going back from the turnaround, the bang end is kinetic: with up to 88 % of the turnaround density in the potential (m²φ²/2), the kinetic fraction at 10¹⁰ is above 0.9998. Slow roll attracts forward and repels backward. So a history that starts potential-dominated, as Kaloper and Padilla assume, must start exactly on the slow-roll trajectory or without a singular bang; otherwise H10's logarithm at the bang is there. | numerical |
| F1 | Any positive density can be set to 1 by a change of coordinates (Jacobian = ρ): one scale alone is a locally absolute structure, without local content. | symbolic |
| F2 | A ratio of two scales is a scalar: invariant under common changes of units, pulled back by coordinates; a non-constant ratio cannot be made constant. | symbolic |
| F3 | With ħ, c, G, v, Λ_QCD the dimension matrix has rank 3: exactly two dimensionless ratios, v/M_Pl and Λ_QCD/M_Pl, are fixed constants of the Standard Model with gravity. | symbolic |
| P1 | For a point particle in any motion the space integral of −T is m dτ/dt; over time, ∫(−T) d⁴x = m τ: accumulated scale breaking is mass times proper time, ħ times the Compton phase. | symbolic |
| P2 | For a gas it is Σ mᵢτᵢ: the total number of Compton ticks times h, independent of coordinates. | symbolic |
| P3 | A massless particle contributes zero for every trajectory. | symbolic |
| A1 | If a mass comes from dimensional transmutation, M = −β(g) ∂M/∂g: all of it is the β-function term of the trace. | symbolic |
| A2 | For m = aΛ + bv the anomaly term returns aΛ and the classical mass term bv: the two origins of S2 are the quantum and classical parts of the trace (O3). | symbolic |
| A3 | A plasma with p = T⁴F(g(T)) has trace ε − 3p = T⁴ β(g) F′(g): without rest masses scale is still broken, at the rate of the running. | symbolic |
| N1 | Our two-origin model is the dilaton framework of Damour and Donoghue 2010 with α fixed and every fermion mass following v: f_A − f_B equals their charge difference (their Table 1 reproduced to 0.2 %). | symbolic + gate |
| N2 | MICROSCOPE: the ratio v/Λ_QCD follows the Newtonian potential at a rate below 2.5 × 10⁻¹² per unit potential. | numerical |
| N3 | The same bound as a shift: ln(v/Λ) differs from its value far away by less than 1.7 × 10⁻²¹ at the Earth's surface and 2.4 × 10⁻²⁰ in the Sun's potential at 1 au. | numerical |
| N4 | A 2 % shift of v/Λ since recombination with a field excursion of one reduced Planck mass needs its universal coupling below 1.2 × 10⁻¹⁰, a cancellation to 7 × 10⁻⁸. | numerical, conditional |
| N5 | Bounds on ln(v/Λ) epoch by epoch: clocks today < 8.4 × 10⁻¹⁷ per year, quasars (z 2 to 4) < 5.3 × 10⁻⁶, CMB + BAO (z 1100) < 1.9 × 10⁻². | arithmetic on published bounds |
| N6 | **Ours, as a calculation.** The ²²⁹Th/⁸⁷Sr frequency ratio, measured to 1.06 × 10⁻¹² (Zhang et al. 2024), responds to v/Λ_QCD with K_q = −1.19 × 10⁴. A repeat of that measurement about 3 years later reaches N5's drift bound, provided its systematic uncertainty, which the authors have not yet given, stays at that level. At 10⁻¹⁵ the limit is the present bound on the drift of α (K_α = −0.82 × 10⁴): 2.2 × 10⁻¹⁸ per year, 38 times below N5. To go further, α must be measured in the same comparison. | numerical |
| N7 | **A calculation of a known kind.** A free massive field carrying ln(v/Λ_QCD) cannot shift it by more than about 2 × 10⁻⁶ between recombination and today without exceeding N5's drift bound, whatever its mass. If it oscillates since recombination, the bound is exact: ≤ 1.9 × 10⁻⁶ at m = H_rec, falling as 1/m. If it starts later, or still rolls, the estimates are 2.2 × 10⁻⁶ and 1.2 × 10⁻⁶. A shift of order 10⁻², the level the CMB tests, needs a field whose motion stops faster than Hubble friction can stop it (N4 prices one). | numerical |
| N8 | **Ours, as a general bound for linear damped motion.** If after recombination the field's amplitude falls as a^(−p) and it moves today at angular frequency ω₀, then Δ < drift × (1+z)^p / ω₀. This bounds the amplitude of the drift; for an oscillating field, a measurement taken near a turning point sees less. A shift of 10⁻² with ω₀ = H₀ needs p ≥ 1.29. The free field has p = 3/2 but ω₀ ≥ H_rec, so it fails. The attractor of Damour and Nordtvedt (imported) has p = 3/4, and with β = 1 it allows Δ < 2.4 × 10⁻⁴, so it fails too. A shift of order 10⁻² therefore needs energy to leave the field, by decay into radiation or particles; no such model is here. | symbolic, numerical |
| N9 | **Ours, an estimate.** A field that also decays can carry a shift of 10⁻² since recombination past today's drift bound if its lifetime lies between about 3.7 × 10⁵ and 8 × 10⁸ years (m = H_rec). The quasar epoch then sees at most 1.3 × 10⁻⁶, below its bound. The decay products are not checked: their energy depends on the field's coupling, which N2 bounds only in combination (N4). | numerical |
| N10 | **Ours, an estimate.** N9's field decays like a fraction of dark matter. Planck allows at most 3.8 % of the dark matter to decay between recombination and today (Poulin, Serpico and Lesgourgues 2016, read). For a shift of 10⁻² this needs the field's coupling d > 0.026 (m/H_rec). With N4, its universal coupling must then cancel to about 4 × 10⁻⁸. That is the full price of a percent-level shift since recombination. | numerical |
| N11 | **Ours, an order-of-magnitude estimate.** A field that decays through gravity (Γ ≈ m³/64πM_Pl², the standard estimate for a modulus) decays 97 to 111 orders of magnitude too slowly for N9, across N9's range of masses. So the field of N9 and N10 cannot be a dilaton or a modulus. It needs an invisible decay into a hidden sector with a coupling not suppressed by M_Pl. | numerical |
| D4 | With a scalar and a heavy neutrino, F1 and F2 are two equations in two free couplings with a non-singular Jacobian (det −8.5 × 10⁻⁴, condition number 101): they fix couplings and predict no observable. | numerical |

### What the proofs change

- **Einstein is recovered, and the edges are named (E1 to E6, H11).** General relativity is this theory with the scale ratios frozen and Λ measured. Every test of GR is passed wherever N2 and N5 hold. The theory departs from GR in one observable (O6) and, in its global form, one equation for Λ. At singularities the principle allows only a bound, not a value (H11).
- **O6 has a refutable form (N2, N5).** Non-universal scale breaking today is below 2.5 × 10⁻¹² per unit potential (free fall), 8.4 × 10⁻¹⁷ per year (clocks). The sharpest coming test is the ²²⁹Th nuclear clock: its frequency responds to v/Λ_QCD with K_q = −1.19 × 10⁴ (Fadeev, Berengut and Flambaum 2021, read), so at equal precision it is about 10⁴ times more sensitive than an atomic clock, mixed with α through K_α = −0.82 × 10⁴. A larger shift in the early universe is allowed only if it switches off by z ≈ 4 and its field has a universal coupling tuned to about 10⁻⁷ (N4). A measurement above these numbers, or a recombination shift without the switch-off, ends O6 as stated.

  **O6, the falsifier in one table** (2σ unless stated; each number is computed in `proofs/core_numbers.py`):

  | Where | What is bounded | Bound | Id |
  |---|---|---|---|
  | free fall, Ti–Pt (MICROSCOPE) | d ln(v/Λ_QCD) per unit potential | 2.5 × 10⁻¹² | N2 |
  | clocks, Yb⁺ against Cs | drift of ln(v/Λ_QCD) today | 8.4 × 10⁻¹⁷ per year | N5 |
  | ²²⁹Th against ⁸⁷Sr (coming) | the same drift | reaches N5 with a repeat ~3 years after the 2024 measurement; at 10⁻¹⁵, limited by α to 2.2 × 10⁻¹⁸ per year | N6 |
  | quasar H₂, z = 2 to 4.2 (3σ) | total shift | 5.3 × 10⁻⁶ | N5 |
  | CMB with BAO, z ≈ 1100 | total shift (m_e alone varied) | 1.9 × 10⁻² | N5 |
  | any free field | shift since recombination | about 2 × 10⁻⁶ | N7 |
  | a decaying field | shift of 10⁻² since recombination | allowed for lifetimes 0.37 Myr to 0.8 Gyr, coupling d > 0.026, universal coupling cancelled to about 4 × 10⁻⁸; decay through gravity is ~100 orders of magnitude too slow, so a hidden sector is needed | N9, N10, N4, N11 |

- **O6 is a theorem, in a stated model.** If mass has two origins, everything observable about "time carried by matter" is one field, ln(v/Λ_QCD), multiplied by one difference, f_A − f_B. This is the refutable core: a bound on free fall (MICROSCOPE) and a bound on clock ratios are bounds on the same quantity (S2, S3).
- **O4 predicts less than it seemed.** In the Standard Model alone F1 gives a top mass (SEED's row E1) and F2 then fails by a small, non-zero amount (D3). With new fields, F1 and F2 can always be met by choosing two couplings (D4). The foundation becomes a prediction only with a third, independent condition.
- **The closure, read through the clock (C3).** Under sequestering the cosmological constant is minus the Compton phase of all matter per unit 4-volume, times κħ/4, plus whatever the stiff ends of the history contribute. Its size over the history so far, 0.41 of the observed Λ, reproduces Lombriser's homogeneous estimate (C4), so the coincidence "matter ticks ≈ 1/(Λ l_P²)" (mass-confusion C-0002) is a known consequence of averaging the trace. The sign depends on three things. Fluids give a negative residual (Avelino; H7). A light scalar rolling into the singularities gives a positive one at a Planck cutoff (H10). Lombriser's positive value belongs to the branch where Λ is free (C5). What is ours is the reading of ⟨T⟩ as Compton phase, and H10.
- **The measured flatness leaves almost nothing for the residual Λ (H8, H10).** Under the global choice, if the transient has decayed before the turnaround, the residual is smaller than 0.42 % of the observed Λ. It is negative for fluids. With a light scalar rolling into the singularities it is positive (H10), and then its sign depends on the Planck cutoff. A dark energy that is still exactly constant when the expansion stops would refute the global form.
- **Space must be closed, now for every ordinary fluid (H1 to H6).** Flat and open self-consistent histories do not exist for any −1 < w < 1/3 (H5 exact for flat, H6 numerical for open dust). This corrects a sentence of Kaloper and Padilla 2014, who assert existence for k ≤ 0; their own conclusion that the universe must be spatially closed is thereby made necessary rather than optional. The closed solutions are Avelino's (2014). A history must produce the Λ that shapes it. With dust this fails for flat space for every Λ, and has exactly one solution for closed space. Refutable: a measurement establishing flat or open spatial geometry, would end O5 in its global form. Radiation (H4) and a light scalar (H10, still in a closed universe) do not change this.
- **The "desert without ticking" is corrected (A3).** With v = 0 the classical clock stops, but an interacting plasma still breaks scale through running: ε − 3p ∝ β. Only a free gas or a theory at a fixed point is traceless.
- **One number from the conversation is corrected.** The epoch at which the Standard Model's λ crosses zero (T = 4.5 × 10¹⁰ GeV) is 1.2 × 10⁻²⁸ s, not 10⁻²⁷ s (D1).

## What is not proved, and may be wrong

- **That the principle has content (partly settled by F1 to F3).** In the language of absolute structures (Anderson, Friedman; Giulini 2007, read in full), a single scale is locally absolute (F1) and only ratios of scales can be dynamical (F2). Stated as a selection rule, "no absolute structure except the causal class", the principle requires v/M_Pl and Λ_QCD/M_Pl to be values of fields: a definite demand on the theory's content. But the demand cannot be refuted by a null result, since a field may couple arbitrarily weakly (Kretschmann's objection in a new place). What is refutable is O6 with its numbers (N2, N5).
- **The anomaly beyond one loop and one scale** (A1 to A3 use the one-loop flow and a single coupling), and the extension of the unit convention to quantum fields** (time-matters D3-015 leaves fields outside its claim).
- **O2 for quantum fields and quantum bound states**: P1 to P3 prove it for classical point matter in any motion, E6 for stationary classical bound systems (the clock reads the total mass), and E6b for non-relativistic hydrogen in an energy eigenstate. It is not proved for a field in a quantum state, nor for a relativistic bound state.
- **Sequestering itself, and which version**: C1 to C4 and H1 to H8 hold in the global reformulation (or the local one with ΔΛ = 0), which needs a history finite in space-time: a closed space and a future collapse. Whether the world is like that is not shown. The global choice is proposed to the author, not adopted (C5). Its consequences are refutable: a measured Ω_K ≥ 0, or a dark energy still constant when the expansion stops, ends it.
- **H8's assumption**: the transient dark energy must have decayed before the turnaround. No model of today's acceleration that satisfies the global version has been found. H10's scalar is not one: it is subdominant at the turnaround (1.5 % of the density there). H10 shows only that such a field is allowed and what it does to the sign. With a Planck-scale cutoff the self-consistent residual Λ is then positive, about 0.88 k/a²_max, and H8's bound tightens to below 0.13 % of the observed Λ. The sign of the residual depends logarithmically on the cutoff, i.e. on Planck physics. Other transients (a component that decays into dust or radiation) are not yet computed. An ekpyrotic potential (w > 1) is excluded by the dominant energy condition, which Kaloper and Padilla assume.
- **H5 against Kaloper and Padilla 2014**: our exact result contradicts one sentence of theirs (existence for k ≤ 0). No prior statement of H5 was found. Their group later requires compact spatial sections (D'Amico et al. 2017). H5 and H6 do not depend on the topology, so they say more: a compact space with k ≤ 0, a flat torus for instance, is not enough for ordinary fluids (REVIEW.md, R11).
- **The singular ends**: the residual Λ is objective only as a bound (H11). In one model the cutoff is physics: an effective bounce acts as a cutoff at 4ρ_c (H12). Whether the world bounces, and how a repeating bounce fits a finite 4-volume, is not shown.
- **Which form of O5**: global or local. Laid out for the author in [DECISION-O5.md](DECISION-O5.md); not decided.
- **The hierarchy v/M_Pl**: an input everywhere; new heavy fields make it worse (naturalness).
- **Dynamics of general relativity, the limiting speed, three dimensions**: none of the sibling projects derives them.
- **An arrow of time from the irreversibility of renormalisation-group flow**: the a-theorem orders theories by scale, not states by time; as stated it inherits its asymmetry from the expansion.

## Layout

| Path | What it holds |
|---|---|
| [`proofs/`](proofs/) | `scale.py` (S1 to S4), `trace.py` (T1 to T5), `desert.py` (D1 to D4), `bridges.py` (B1 to B7), `core_numbers.py` (N1 to N5), `anomaly.py` (A1 to A3), `duration.py` (P1 to P3), `absolute.py` (F1 to F3), `closure.py` (C1 to C5), `synthesis.py` (G1 to G3), `selfconsistency.py` (H1 to H10), `translation.py` (E1, E1b, E1c, E2 to E6): each proposition is a function that fails if the statement is false |
| [`tests/`](tests/) | the same propositions as a test suite |
| [`related/`](related/) | the sibling repositories as submodules: `seed`, `dessert`, `time-matters`, `mass-confusion`, `quasars` |
| [`handover/`](handover/) | the page and the exploratory scripts of the session of 2026-12-07; D3 and D4 call `seed_lambda.py` from there. Its numbers were produced with no plan fixed beforehand and are pointers, except where a proposition above re-derives them |
| [`drafts/`](drafts/) | four issue drafts for time-matters, filed as issues #34 to #37 |
| [TRANSLATION.md](TRANSLATION.md), [REVIEW.md](REVIEW.md) | the dictionary Einstein ↔ objectivity with its edge cases; the self-review |
| [SUMMARY.md](SUMMARY.md) | the theory on one page; the first chapter of the released document |
| [DECISION-O5.md](DECISION-O5.md) | the one open choice of the theory, global or local O5, on one page, for the author |
| [`tools/`](tools/), [`.github/workflows/`](.github/workflows/) | the release: `build_document.py` assembles this page, TRANSLATION, BRIDGES, PLAN and REVIEW into one document; the workflow `proofs` runs the suite on every push; the workflow `document` runs it again and, only if it passes, builds the document as PDF, HTML and Markdown and publishes it |

After a clone: `git submodule update --init`, then `pip install -r requirements.txt` and `python -m pytest -q`.

**The document.** Every push to `main` whose proofs pass replaces the pre-release [document-latest](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/releases/tag/document-latest) with the theory as one PDF, HTML and Markdown file, stamped with the commit and the number of passing tests. The same HTML is served at [clickbytes.github.io/THEORY-OF-OBJECTIVITY](https://clickbytes.github.io/THEORY-OF-OBJECTIVITY/), with the PDF beside it ([objectivity.pdf](https://clickbytes.github.io/THEORY-OF-OBJECTIVITY/objectivity.pdf)). A tag `v*` makes a fixed release. To build the Markdown locally: `python tools/build_document.py` (writes `build/objectivity.md`).

## Rules

Assumed and derived are kept apart. A negative result is kept. Nothing is called new without a literature search that is described. No parameter is introduced only to fit an expected result. A number in this file comes from a proposition in `proofs/`.
