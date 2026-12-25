---
title: "Objectivity: the Special Theory of Objectivity"
subtitle: "Built from commit 7933ea2 on 2026-12-25; 234 tests pass"
author: "Paweł Potępa (clickbytes)"
date: "2026-12-25"
lang: en
---

> This document is assembled automatically from the files of [the repository](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b). The proofs are the Python files linked in the text; they are run by the test suite before every release.

# The theory on one page {#ch-summary}

**Status: a proposal, not a confirmed theory.** Unpublished and not peer reviewed. It is a way of putting known physics together, plus one optional hypothesis that can be left out: ΔΛ = 0, which needs a closed universe. Every number below comes from a proof in this repository, and the proofs run before every release of this document.

## The principle

A statement about the world is **objective** exactly when it stays the same under every admissible change of description. Einstein's relativity is this principle for one change, coordinates. The proposal is that five changes belong together: coordinates, units, the reference clock, the labelling of a history, and the renormalisation scale. Read as a selection rule, it says that **an objective theory contains no absolute structure except the causal class.**

## What follows

- **Time is broken scale.** The trace of the energy-momentum tensor, T, measures how far matter is from having no scale. Integrated along a history, −T counts Compton ticks: ∫(−T) d⁴x = Σ m τ = ħ × (Compton phase) (P1). A massless particle has T = 0 and no proper time (P3). For a whole isolated body whose size stays bounded (with non-negative energy density and causal energy flow), the accumulated trace divided by Mc² is the proper time of its centre of energy, up to an endpoint term (O2); this says nothing about its parts. A bound clock reads its whole mass, binding included, when its own gravity is negligible (E6; E6b for hydrogen, E6d for the Dirac electron). For a self-gravitating one the trace integral is Mc² − 6∫PN dV (E10).
- **Einstein is recovered.** General relativity is this theory with the mass ratios v/M_Pl and Λ_QCD/M_Pl frozen and Λ taken as measured (E1 to E7). Every test of general relativity is passed wherever the bounds N2 and N5 hold and any universal scale field is within E8b.
- **One new observable (O6).** If v/Λ_QCD varies, kinds of matter keep different time and fall differently. Today the drift is below 1.04 × 10⁻¹⁶ per year (N5). The ²²⁹Th nuclear clock is expected to be much more sensitive than an atomic clock, by a factor not yet established (N6). A free field with a linear coupling cannot have shifted v/Λ_QCD by more than about 2 to 3 × 10⁻⁶ since recombination (N7). The Damour–Nordtvedt attractor allows about 3 × 10⁻⁴, as an estimate for one coupling (N8). With a linear coupling, a shift at the percent level needs a field that loses its energy: a decaying field with a lifetime between about 0.37 Myr and 0.8 Gyr would do, and its products are allowed if its coupling per reduced Planck mass is d > 0.026, at the price of a universal coupling tuned to about 2 × 10⁻⁸ (N9, N10). Decay through gravity is about 100 orders of magnitude too slow (N11), so such a field would need a hidden sector. *Noted (2026-12-25): this is not enough. Free fall toward the Sun excludes that coupling and tuning, unless an unspecified hidden sector, decay products included, screens the field (notes at N4 and N10 in [theory.md](#ch-theory)).* A quadratic coupling needs no decay (N12), but not every bound on it has been checked.
- **The closure (O5): local form, global form optional.** Under vacuum-energy sequestering, Λ = κ⟨T⟩/4 + ΔΛ (C5). With ΔΛ = 0, the global form, Λ is fixed by the history of matter. Space must then be closed (H5, H6), and the present acceleration must be transient. If that transient has decayed by the turnaround (H8's assumption), the constant part of Λ is below 0.42 % of the observed value. With ΔΛ free, the closure adds nothing to general relativity's cosmology. The theory takes the local form as its base and keeps ΔΛ = 0 as a named optional hypothesis; both are laid out in [decision-o5.md](#ch-decision-o5).

![The principle, its five changes of description, how general relativity sits inside it, what objectivity adds, and where the correspondence stops.](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/correspondence-map.svg)

## In equations

Natural units (ħ = c = 1) unless shown. Each line names the proposition that proves it.

Time is accumulated scale breaking, for any motion of point matter (P1):

$$\int (-T)\,\mathrm{d}^4x \;=\; \sum_i m_i\,\tau_i \;=\; \hbar\,\Phi_{\text{Compton}}$$

A stationary, isolated bound system reads its whole mass, binding included, when its own gravity is negligible (E6; E6b, E6d for hydrogen). With self-gravity the trace integral is Mc² − 6∫PN dV, short of its mass by about 2|W| (E10):

$$\int (-T)\,\mathrm{d}^3x \;=\; M c^2$$

Two origins of mass give one observable: the mass ratio of two kinds of matter moves only with v/Λ_QCD (S2), and free fall follows the local scale (S3):

$$\mathrm{d}\ln\frac{m_A}{m_B} \;=\; (f_A - f_B)\,\mathrm{d}\ln\frac{v}{\Lambda_{\mathrm{QCD}}}, \qquad f \;=\; \frac{\partial \ln m}{\partial \ln v}, \qquad \mathbf{a} \;=\; -c^2\,\nabla \ln m$$

The closure, with ΔΛ free (local, the base) or ΔΛ = 0 (global, optional) (C5):

$$\Lambda \;=\; \frac{\kappa}{4}\,\langle T \rangle \;+\; \Delta\Lambda$$

A black hole's lifetime counted in its own Compton ticks, with S its Bekenstein–Hawking entropy and g its emission coefficient (E5c):

$$N_{\text{ticks}} \;=\; \frac{S^2}{64\pi^2 g}$$

At a singular end only a bound is objective (H11); an effective bounce turns the cutoff into physics (H12):

$$\Lambda_{\text{res}}(\rho_{\text{cut}}) \;<\; \Lambda_{\text{edge}}, \qquad H^2 = \frac{\rho}{3}\left(1 - \frac{\rho}{\rho_c}\right) \;\Rightarrow\; \rho_{\text{cut}} = 4\rho_c$$

## Where the theory is silent

At singularities, results depend on a cutoff. By the principle (change 5) only what survives every cutoff is objective, and that is a bound: the residual Λ stays below the value at which the history still recollapses (H11). An effective bounce turns the cutoff into a physical density, 4ρ_c (H12). Starting the history with inflation does not help: the bang end is generically kinetic (H13). The Planck regime, quantum fields in general and black-hole interiors are stated edges (correspondence.md, section 4).

## How it can fail

- A drift or a free-fall difference above the bounds of N2 and N5 would not end O6: it would be the effect O6 describes. N7 and N8 limit particular fields; a larger shift since recombination would count against those fields, not against O6.
- The two-origin model: detected clock drifts or free-fall differences that no single d ln(v/Λ_QCD) explains.
- In the global form only: a measured Ω_K > 0 beyond errors, or a dark energy that stays constant for good.
- Anywhere: a contradiction between two rows of the dictionary (correspondence.md, section 5), or a proof that fails. The suite runs on every change.


# The theory in full {#ch-theory}

> 2026-12-14 scope update: [SEED integration and proposed controls](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/o4-scope-audit.md). Existing hypotheses and sealed results are unchanged.


**Status: a proposal, not a confirmed theory.** Unpublished and not peer reviewed. Every ingredient is known physics; what is proposed is how the pieces are put together, plus one optional hypothesis that can be left out: ΔΛ = 0, which needs a closed universe. This repository states the proposal, proves what can be proved, and says of everything else whether it is imported, postulated or open.

Author: Paweł Potępa (clickbytes). The research behind it lives in five sibling repositories, pinned here as submodules under [`related/`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/related).

## The principle

> A statement about the world is **objective** exactly when it stays the same under every admissible change of description at once.

Einstein's relativity is this principle for one kind of change, the change of coordinates. The proposal is that there are five, and that they belong together. The correspondence between the two theories, and where it stops (singularities, the Planck regime, quantum states), is in [correspondence.md](#ch-correspondence).

| # | Change of description | What stays the same | Where it is worked out |
|---------|--------------------------------|------------------------------------|-------------------------------|
| 1 | coordinates | intervals, causal order | general relativity |
| 2 | units (a common scale of all masses and lengths) | ratios of masses, of rates, of lengths | time-matters, direction D3 |
| 3 | the reference clock | ratios of rates between processes | time-matters, direction D5 |
| 4 | the labelling of a history | the order of records | time-matters, direction D1 |
| 5 | the renormalisation scale | physical amplitudes; the flow itself | SEED and its fork DESSERT |

Changes 2 and 5 coincide once a regulator is present: a change of units with the regulator held fixed alters v/Λ_QCD (B7). They are listed apart because they are worked out in different projects and because they differ where no regulator is needed (classical physics).

## Relation to general relativity

General relativity is this theory with changes 2 to 5 frozen: G, Λ and every mass ratio held constant (E7). The correspondence is in [correspondence.md](#ch-correspondence) and is proved row by row (E1 to E7, with E1b, E1c, E5b and E5c).

- **Exact.** The two theories agree wherever the ratios v/M_Pl and Λ_QCD/M_Pl are constant and Λ is taken as measured. A change of units is then a symmetry of Einstein's equation for any metric (E1 to E1c). A universal variation of scale is, as far as matter can tell, a different metric (E2, Dicke's running units). A particle's proper time is accumulated scale breaking (P1, E3), and a bound clock reads its total mass (E6). A black hole's lifetime, counted in its own ticks, is a pure number fixed by its entropy (E5 to E5c).
- **Different.** Objectivity adds one observable, a composition-dependent variation of scale (O6, bounded by N2 and N5; the ²²⁹Th nuclear clock is expected to be much more sensitive to it than an atomic clock at equal fractional precision, by a factor not yet established). In its global form it adds one equation, Λ = κ⟨T⟩/4, which requires a closed universe (H5, H6).
- **Silent, with one objective bound.** At singularities, values depend on a cutoff (H7, H9, H10), and by change 5 they are not objective until the cutoff is replaced by physics. What does not depend on the cutoff is a bound: the residual Λ stays below the largest value at which the history still recollapses (H11). The same silence holds in the Planck regime, for general quantum states and inside black holes. These are the theory's stated edges, not hidden gaps.

## The central object

One quantity appears in all of it: the **trace of the energy-momentum tensor**, T = T^μ_μ, which measures how far matter is from having no scale of its own.

- For matter at rest, T = −ρc²: the density of rest energy, that is, of Compton ticks (proved, [T1](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/trace.py)).
- For radiation and for anything without rest mass, T = 0 (proved, T1, T3).
- For a field, T is exactly its mass term: −m²φ² at conformal coupling (proved, T2).
- In quantum theory T also contains the β-functions (the trace anomaly; derived at one loop in A1 to A3).
- If the space-time average of curvature vanishes, the cosmological constant is Λ = κ⟨T⟩/4 (proved as a conditional, T4). The premise follows in global vacuum-energy sequestering (C1); the local version adds a free constant (C5). The theory takes the local one as its base, and keeps the global one (ΔΛ = 0) as a named optional hypothesis; the local form does not explain the value of Λ. Under the optional hypothesis, space must be closed (H5, H6), the residual Λ is negative for fluids with p ≤ ρ/3 (C3, H7), positive with a light scalar rolling into the singularities and a Planck cutoff (H10), and in either case below 0.42 % of the observed Λ if the transient dark energy has decayed before the turnaround (H8).

## The principle as a selection rule

Read with the notion of absolute structure (a field that is not dynamical, or whose solutions are all locally equivalent): **an objective theory contains no absolute structure except the causal class.** F1 shows that one scale is always locally absolute, so the rule can only concern ratios of scales; F3 counts the ratios that the Standard Model with gravity holds fixed: v/M_Pl and Λ_QCD/M_Pl. The rule asks that they be fields. Its observable consequence is O6, bounded by N2 to N5. Under sequestering half of the rule is met: the overall ratio m/M_Pl becomes a quantity fixed by the whole history, universally, so without any composition-dependent signal (G1 to G3). Of the two ratios of F3, the one left absolute is v/Λ_QCD, the one O6 bounds. Here the rule is applied only to those two ratios of mass scales. The model also holds fixed pure numbers, among them the fine-structure constant α and the Yukawa couplings (N1); whether the rule should make them fields too is open.

## The postulates

| | Postulate | Standing |
|---------|--------------------------------------------|--------------------------------------------------------|
| O1 | There are two invariant structures: the causal one (light cones), which matter does not carry, and the breaking of scale T, which matter does carry. | T1 to T3 proved here; that clock rates can be assigned to matter and causal structure cannot is imported from time-matters (D3-001, D3-003) |
| O2 | Time is broken scale: for an isolated body of bounded size, the scale breaking accumulated by the whole body, ∫(−T) d⁴x / Mc², is the proper time of its centre of energy, up to a bounded term at the two ends of the history. A place where T = 0 adds nothing to this sum, but that alone does not rule out counting there. | **a theorem for classical stresses, in this scope** (flat spacetime, conserved symmetric stress, M > 0, nothing entering at infinity, and a body that is static or periodic, or of bounded size with non-negative energy density and causal energy flow; the finite-time form of E6, [moving-calorimeter.md](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/moving-calorimeter.md); known physics; that note is not in the proof register). Particle by particle for point matter: P1 to P3, ∫(−T) d⁴x = Σ mᵢτᵢ, for any motion. Self-gravitating bodies (E10), open systems and the universe as a whole are outside it. Open for fields in a quantum state. If "objective duration" is meant for all duration, gravity's included, it is a definition, or else doubtful, and not a result |
| O3 | Scale is broken by the masses written into the equations (made from the Higgs value v), and by the way coupling strengths change with energy (β-functions), which is where the strong scale Λ_QCD comes from. | **proved in a one-scale model** (A1, A2): the strong-scale mass is entirely the anomaly term; the Higgs-made mass is the classical term |
| O4 | Foundation: the Higgs self-coupling and its β-function are both close to zero at the Planck scale, not necessarily exactly zero (F1, F2). | **postulate.** The exact form is known from Shaposhnikov and Wetterich 2009; with no unknown particles it disagrees with today's data (D3). Weaker forms, λ = 0 alone or both conditions at a scale below M_Pl, are about 2 standard deviations off (EUREKA R345, outside this repository). With new particles the exact form can be met in principle (D4, L11) |
| O5 | Closure (local form): Λ = κ⟨T⟩/4 + ΔΛ with ΔΛ a free constant. Optional hypothesis: ΔΛ = 0, the vacuum curvature fixed by the history of matter. | For the optional hypothesis: **derived under global sequestering** from the variation of its global variables (C1); ⟨R⟩ = 0 then follows with Einstein's equation, and need not hold where that equation is modified, as at the bounce of H12; in the local version (C5) it holds only if a free flux constant ΔΛ vanishes, which that version leaves to observation; with P1 and P2 it becomes C3: Λ counts the Compton phase of all matter per unit 4-volume, with a minus sign. Sequestering itself (a finite history, a future collapse) is imported, not derived |
| O6 | Observability: in a model where only mass scales vary, comparing at one place clocks that do not run on gravity, and the fall of test bodies, reveals a change of scale only if it differs between kinds of matter. | **proved** in the two-origin model (S1 to S4) |

O6 speaks of differences between kinds of matter. A change common to all masses, measured against the Planck mass, is not a change of units: comparisons between matter clocks cannot see it, but an orbit timed by atomic clocks can. Lunar laser ranging gives Ġ/G = (−5.0 ± 9.6) × 10⁻¹⁵ per year (one standard error; Biskupek, Müller and Torre 2021, arXiv:2012.12032). In this model, with Einstein gravity, a constant Planck mass, uniform linear drifts, fixed Yukawa couplings and the Sun, Earth and Moon changing mass like the nucleon, and the atomic-clock limits on the drifts of α and of v/Λ_QCD, that is d ln(m_N/M_Pl)/dt = (−2.5 ± 4.8) × 10⁻¹⁵ per year (EUREKA R342, outside this repository). It is the known limit on G in other words; no change is detected.

*Noted (2026-12-25): a field that changes u = ln(v/Λ_QCD) may also move Λ_QCD against the reduced Planck mass, d ln(Λ_QCD/M_Pl) = c du. This text does not fix c. A row that uses gravity or the expansion should state the c it uses.*

## What is proved in this repository

`python -m pytest -q` runs all of it (see the [README](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/README.md) for setup). The bridges to established results, B1 to B7, are in [bridges.md](#ch-bridges). The dictionary between general relativity and this theory, with its edge cases, is in [correspondence.md](#ch-correspondence). The order of work is in [plan.md](#ch-plan); the self-review is in [review.md](#ch-review).

![The propositions by group, and how each is proved: symbolic (exact algebra in sympy), numerical (integration or root finding), or both.](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/proof-kinds.svg)

| Id | Statement | Kind |
|---------|------------------------------------------------------------------------------------------------|---------|
| S1 | A common change of the two mass scales multiplies every mass by one factor; every ratio is unchanged. | symbolic |
| S2 | For masses m = aΛ + bv, d ln(m_A/m_B) = (f_A − f_B) d ln(v/Λ), f the Higgs-made fraction of the mass (in general the log-slope d ln m/d ln v, which can lie outside 0 to 1). One number, v/Λ, carries everything two kinds of clock can compare. | symbolic |
| S3 | A body whose mass depends on position falls at rest with a = −c² ∂ ln m; two kinds differ by −c² (f_A − f_B) ∂ ln(v/Λ). Clocks and free fall test the same number. | symbolic |
| S4 | The matrix of rates of kinds i under conditions j has minors (a₁b₂ − a₂b₁)(Λ₁v₂ − Λ₂v₁): the kinds share one time exactly when they have one composition or v/Λ is constant. | symbolic |
| T1 | Perfect fluid: trace = −ρ + 3p; −ρ for dust, 0 for radiation. | symbolic |
| T2 | Massive scalar on shell: trace = (6ξ − 1)(∂φ)² + (6ξ − 2)m²φ²; −m²φ² at ξ = 1/6. | symbolic |
| T3 | Maxwell field in n dimensions: trace = (1 − n/4)F²; zero in n = 4. | symbolic |
| T4 | Trace of Einstein's equations: −R + 4Λ = κT; with ⟨R⟩ = 0 assumed, Λ = κ⟨T⟩/4. | symbolic, conditional |
| T5 | The Friedmann equations satisfy T4's identity. | symbolic |
| D1 | Radiation era: t = √(90/(32π³g)) M_Pl/T² = 2.34 × 10⁻⁷ s (GeV/T)² for g = 106.75. | symbolic + arithmetic |
| D2 | With v = 0 Higgs-made masses vanish, and the classical rate left is d ln T/dt = −1/(2t). (A3: the running still breaks scale.) | symbolic |
| D3 | Standard Model alone: λ(M_Pl) = 0 at a top pole mass of 170.97 GeV, where β_λ(M_Pl) = +1.3 × 10⁻⁴; at 172.57 GeV (the average of direct measurements, which is not the same quantity as the pole mass; the pole mass from cross sections is 172.4 ± 0.7 GeV), λ(M_Pl) = −0.0103. | numerical, three loops |
| C1 | Under vacuum-energy sequestering (Kaloper and Padilla 2014, read in full) the premise of T4 is a consequence: the trace of their field equation averages to ⟨R⟩ = 0, and Λ = κ⟨T⟩/4. | symbolic |
| C2 | A constant vacuum energy drops out of the sequestered source exactly. | symbolic |
| C3 | **Ours (the reading).** With P1: Λ_res = −(κħ/4) Φ/V₄, Φ the total Compton phase of all matter in the history and V₄ its 4-volume. Whether matter that has fallen into a black hole still counts in Φ after it reaches the singularity is not decided. For a homogeneous average of fluids, ordinary matter and radiation can only make Λ_res ≤ 0 (known: Avelino 2014); a light scalar rolling into the singularities can make it positive (H10); averaging over collapsing cells instead can give a positive value (Lombriser 2019). | symbolic |
| C4 | **Known (Lombriser 2019, arXiv:1901.08588, read in full; reproduced as a gate: his 81 % with factor ½ is twice ours).** Averaged over the history so far (flat ΛCDM), \|Λ_res\|/Λ_obs = (Ω_m/4Ω_Λ)·t₀/∫a³dt = 0.41. | numerical |
| G1 | In sequestering matter couples to λ²g, so every mass of every kind scales by the same λ; every ratio, v/Λ_QCD included, is independent of λ. | symbolic |
| G2 | Hence λ has no composition-dependent charge: the Eötvös parameter of any pair vanishes identically, and λ escapes N2 to N5. | symbolic |
| G3 | **Ours.** Of the two fixed ratios of F3, sequestering makes the overall one (m/M_Pl) historical and leaves v/Λ_QCD untouched: one absolute ratio is left, exactly the one O6 can see. | symbolic |
| H1 | **Ours.** In flat space a dust history with the residual Λ it produces is never self-consistent: \|Λ\| comes out as twice κ⟨ρ⟩/4 for every Λ. | symbolic |
| H2 | Closed space, dust, Λ → 0 (the cycloid): the ratio is 0, also inconsistent. | numerical |
| H3 | **Known (Avelino 2014, arXiv:1410.4555, read in full), reproduced as a gate for constant w.** With closed space a self-consistent dust history exists: at maximum expansion \|Λ\|/3 = 0.938 k/a²_max (matter term 1.938, curvature −1). With ΔΛ = 0 space must be closed. | numerical |
| H4 | **Ours.** Radiation (T = 0) does not enter ⟨T⟩ but lengthens the history; with a_eq/a_max ≤ 1/3400 it moves u* by 0.09 % (less than 10⁻³ of itself). The closed self-consistent history is insensitive to radiation. Radiation is taken as traceless here and in C3; by A3 an interacting plasma has a trace, and its effect is not computed. | numerical |
| H5 | **Ours; corrects a statement of Kaloper and Padilla 2014.** Flat space, one fluid with −1 < w < 1/3: \|Λ\| / (κ⟨−T⟩/4) = 2(1−w)/(1−3w) > 1 for every Λ (exact, Wallis integrals). No flat history closes on itself; KP 2014 (arXiv:1406.0711, after their eq. 46) assert that one exists for k ≤ 0. | symbolic |
| H6 | **Ours.** Open space (k < 0) with dust: the same ratio is above 2 for every Λ. | numerical |
| C5 | In the local formulation of sequestering (Kaloper, Padilla, Stefanyszyn, Zahariade 2016, read in full) Λ = ⟨T⟩/4 + ΔΛ with ΔΛ = κ²⟨R⟩/4 free (with a modified gravity equation, as at the bounce of H12, ΔΛ is the flux ratio Λ − ⟨T⟩/4 and no longer equals κ²⟨R⟩/4). C1 is its case ΔΛ = 0. C3 and H1 to H6 hold in the global version, or in the local one with ΔΛ = 0. | symbolic |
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
| E5 | A black hole's Hawking lifetime counted in its own Compton ticks is 3840π (M₀/m_Pl)⁴ (photon-only evaporation law, imported): a pure number, the objective form of the lifetime; about 8 × 10¹⁵⁵ for a solar mass. The hole's tick is a chosen reference frequency: O2 does not supply it, since O2 does not cover self-gravitating bodies. | symbolic |
| E5b | E5 for any emission law dM/dt = −g ħc⁴/(G²M²), g a pure number (species, greybody factors): the lifetime in ticks is (M₀/m_Pl)⁴/(4g). The fourth power and the absence of dimensionful constants do not depend on the emission physics; only the coefficient does. | symbolic |
| E5c | With the Bekenstein–Hawking entropy (imported), S/k_B = 4π(M/m_Pl)², the lifetime in the hole's own ticks is S²/(64π²g); for E5's law, 240 S²/π. A horizon's lifetime and its entropy are one pure number up to a constant. In Planck times the lifetime goes as S^(3/2), which is standard; in the hole's own ticks it goes as S². That is elementary, and one search did not find it stated; it is not called new. | symbolic |
| E6 | **Known (von Laue 1911).** For a stationary closed system the stresses integrate to zero (T^ij is a total divergence when ∂ₖT^ik = 0), so ∫(−T)d³x = Mc² with M the total mass, binding included: a bound clock reads its whole mass. The step ∂ₖT^ik = 0 holds in flat space without self-gravity; for a self-gravitating body see E10. | symbolic |
| E6b | **E6 for a quantum bound state** (non-relativistic hydrogen, energy eigenstates). The stresses integrate to 2⟨K⟩ + ⟨V⟩ = 0, which is the quantum virial theorem (known); checked on four explicit wave functions. So a hydrogen atom's clock reads its whole mass, binding included. Relativistic corrections: E6d. Not covered: radiative corrections and the proton. | symbolic |
| E6c | **E6's condition is isolation.** Radiation in a periodic box is stationary, but its stresses integrate to ρV, not zero, because von Laue's argument needs a vanishing flux through a boundary. Its −T integrates to zero: the box of light reads no mass, in agreement with P3. | symbolic |
| E6d | **The relativistic bound clock.** For the Dirac electron in a Coulomb field (ground state; nucleus external, QED trace anomaly left out), the ticks m⟨β⟩ equal the energy E = m√(1 − (Zα)²) exactly, to all orders in Zα. E6b is its non-relativistic limit. Known as the relativistic virial theorem of the Dirac–Coulomb problem. | symbolic |
| E7 | GR is the frozen sector. By S2, with f read as the log-slope of a clock's frequency in v (fixed α and Yukawa couplings, clocks that do not run on gravity), every ratio of matter clocks drifts as (f_A − f_B) d ln(v/Λ_QCD), so all ratios of matter clocks are constant exactly when v/Λ_QCD is frozen. The two ratios of F3 are invariant under change 2, so freezing them is objective, not a choice of units. | symbolic |
| E8 | **What light sees (2026-12-16; known physics: the conformal invariance of null rays and the optical metric; PPN γ for a conformally coupled scale is the Brans–Dicke relation).** Write a static metric as ds² = N²(−c²dt² + h): a rate field N times an optical geometry h. A null ray's travel time does not depend on N, so light (T = 0) reads h and matter at rest reads N. In the weak field light is bent by 2(1 + γ)GM/(bc²). If a share f of the Newtonian potential is a universal scale variation (E2) and the rest is metric of general-relativistic form, γ = 1 − 2f: matter falls with the whole potential, light sees 2(1 − f) of it. Pure scale gravity (f = 1) gives γ = −1, no bending at all. | symbolic |
| E8b | **Light bounds the universal scale share.** Cassini (Bertotti, Iess and Tortora 2003; value confirmed by search, not read in full): γ − 1 = (2.1 ± 2.3) × 10⁻⁵ at 1σ, so f ≤ 1.25 × 10⁻⁵ at 2σ for the Sun's potential (Brans–Dicke reading: ω ≥ 4.0 × 10⁴). This bounds the universal variation; N2 bounds the composition-dependent one (O6). | symbolic |
| E8c | **What space keeps when time is given to matter** (known physics in its parts: the optical metric's curvature fixes the light deflection, Gibbons and Werner 2008, arXiv:0807.0854, by search; our reading is the split of roles). In ds² = N²(−c²dt² + h) the causal order of events, which can signal which, depends on h only, because N² > 0; no clock is needed for it. In the weak field h = (1 + 4(1 − f)U)δ, and to first order its Ricci scalar is 32π(1 − f)Gρ/c². That is twice the curvature of the spatial metric of general relativity, 16πGρ/c², which the same computation reproduces. Light bending measures this curvature, and Cassini puts 1 − f within 1.25 × 10⁻⁵ of 1 (E8b). Time can be carried by matter (E9); space cannot be flat: it keeps a curved optical geometry and the causal order. | symbolic |
| E8d | **What light sees in strong gravity** (known physics: the optical geometry). Outside a static star of any compactness, the optical geometry is h = dr²/(1 − 2M/r)² + r²dΩ²/(1 − 2M/r). Its circles are smallest at r = 3M, where the circle is a geodesic of h: the photon sphere belongs to h alone. The optical distance to the horizon diverges logarithmically. A massive body feels (1 − 2M/r)(1 + L²/r²), whose rest-mass term is N² itself; its innermost stable orbit, 6M, needs N. Light reads h; matter reads N and h. | symbolic |
| E9 | **What matter reads and what only geometry reads** (answers N-03 and N-04 of the [Middle Ground intake](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/pressure-radiation-stress.md)). For a static perfect fluid at constant v/Λ_QCD, d ln N = −dP/(ε + P), so the clock ratio between two places inside matter follows from the ordered readings of P and ε, with no G, radius or clock. For constant density N(ε + P) is constant exactly. The two stars of N-03 (2GM/(Rc²) = 9/25 and 16/25) both have P/ε = 1/10 somewhere inside, and their clock ratios to infinity are 8/11 and 6/11; the part read from matter is 10/11 in both, and the difference is the vacuum part √(1 − u) = 4/5 and 3/5, where P = 0 (N-04). | symbolic |
| E9b | **The clock rate is the inverse energy per particle** (Klein 1949, μ√g₀₀ constant; abstract read by search). For a cold star of one species at constant v/Λ_QCD, μ = dε/dn = (ε + P)/n, and d ln μ = dP/(ε + P). With the balance of E9, μN is constant: the clock rate at a place is the inverse of the energy per particle there, N(b)/N(a) = μ(a)/μ(b). This is time read from matter in the most literal form. Checked on a polytrope; constant density (E9) is its incompressible limit. Numerically, in a 1.4 M☉ SLy neutron star μN is constant to 1.5 × 10⁻⁶; the energy per baryon is 1.27 times higher at the centre (SIRA T98). | symbolic |
| E10 | **E6 with gravity.** E6 sets ∂ₖT^ik = 0; with gravity the force density is not zero. For a static spherical star the field equation makes the Tolman integral ∫(ε + 3P)N dV equal to the surface flux, Mc²: what gravitates is ε + 3P. The trace integral is then Mc² − 6∫PN dV; O2 does not cover this case. In the weak field 6∫P dV = 2\|W\| (uniform sphere: a deficit of (6/5)GM/(Rc²)), about 10⁻⁹ for the Earth and tens of percent for a neutron star. Numerically, for SLy stars (SIRA T98) the Tolman integral is Mc² to 3 × 10⁻⁶, and the trace deficit is 0.22, 0.34 and 0.65 of Mc² at 1.0, 1.4 and 2.0 M☉. E6 holds when gravitational binding is negligible; E6b to E6d (atoms) are unaffected. | symbolic |
| E11 | **What light sees in an expanding universe.** Flat FRW is a conformal factor times Minkowski, ds² = a(η)²(−dη² + dx²). Maxwell's equations in it are exactly the flat ones, and null rays are straight lines. A comoving observer measures E = ω/a, so 1 + z = a_obs/a_em. In the other description, flat space with every mass proportional to a (E2; Wetterich 2013, arXiv:1303.6878, abstract), the photon keeps ω and an atomic line scales with the mass, giving the same 1 + z. Light alone does not see the expansion: the redshift is the ratio of the scale of matter at observation and at emission. This compares mass scales; O2, which covers isolated bodies, does not cover it. | symbolic |
| L1 | **The space of theories, ours as placed.** Special relativity goes to Newton as 1/c → 0: dτ/dt = √(1 − v²/c²) → 1, absolute time returns. | symbolic |
| L2 | General relativity goes to special relativity as G → 0 and to Newton as 1/c → 0, and the two limits commute (static weak field). | symbolic |
| L3 | An axis for objectivity that ignores c is inconsistent. With the variation as a field of fixed gradient, the limits 1/c → 0 and ε → 0 disagree: an infinite force against none. Measured per unit c⁻², as N2 measures it per unit potential U = GM/rc², they agree. | symbolic |
| L4 | **Sourced through gravity (Damour–Donoghue form), every order of the limits 1/c, G, ε → 0 agrees.** In the Newtonian corner clocks of different matter agree but the matter falls differently. Without gravity both effects vanish: the corners without gravity fold onto ε = 0. | symbolic |
| L5 | Time is carried between corners as the tick count times the Compton time ħ/(mc²). The count diverges as c → ∞ or ħ → 0, and the product stays τ. For m = 0 it is 0 × ∞: a massless particle has no proper time (P3). | symbolic |
| L16 | **Friedmann with a varying ratio.** Dust of mass m(φ) = m₀(1 + fφ) and a light field φ(t): the total energy obeys the continuity equation exactly when φ'' + 3Hφ' + V' = −f n m₀ (the Bianchi identity); with φ' = 0 it is Friedmann's dust model (E7). | symbolic |
| L15 | **The coupling scale.** With the variation per unit potential d = 2M_Pl²/M_\*² (L8, unit charges) and MICROSCOPE's bound 2.5·10⁻¹², M_\* > 9·10⁵ M_Pl. A coupling "tied to the Planck mass" must be a million times weaker than gravity's own scale, or the charges of source and probe must be small. Open question (2026-12-16, SIRA S128): in Damour and Donoghue 2010 (eqs. 18, 26, 27) a pure trace coupling is d_mi = d_g and leaves v/Lambda unchanged at linear order, so L15's identification of the variation of ln(v/Lambda) with L8's d ("unit charges") needs the author's reading; see docs/plan.md, open question. Derived 2026-12-16 (SIRA S166, `proofs/trace_coupling.py`, from DD eqs. 2, 8, 111, 112): the variation is d ln(v/Λ)/dU = −(d_h − d_g)α_E with source charge α_E = d_g + (d_h − d_g)Q_E. A pure trace coupling gives zero, and MICROSCOPE then bounds nothing (only γ: M_\* ≥ 400 M_Pl from Cassini, DD eq. 77). A consistent Higgs-only coupling gives d·Q_E with Q_E ≈ 0.08 for the Earth, so M_\* > 2.5·10⁵ M_Pl, not 9·10⁵: the number above holds only for unit source charge, which L8 assumes by sourcing the field with the whole trace while the probe responds with charge f. Which reading is meant is the author's question. | numerical |
| L14 | **What F2 says.** The classical trace of the quartic, 4V − φV′, is zero for every λ. The quantum trace is the anomaly term (β_λ/4)φ⁴. F1 removes the quartic; F2 removes its share of the trace anomaly. Nothing in the trace forces β_λ to vanish when λ does: in the Standard Model β_λ = 1.3·10⁻⁴ at the top mass where λ = 0 (D3). So F2 is an extra postulate, motivated by the principle but not implied by it. | symbolic |
| L13 | **The atom-interferometer corner is worked out but not competitive.** 85Rb against 87Rb (η = 1.6 ± 1.8 ± 3.4·10⁻¹², arXiv:2005.11624, abstract read) bounds d ln(v/Λ)/dU only to 2.0·10⁻⁶, 8·10⁵ times weaker than MICROSCOPE: two isotopes differ in Higgs-made fraction by 4.6·10⁻⁶ (Ti against Pt: 2.8·10⁻³). | numerical |
| L12 | **The Newtonian limit of objectivity.** For a particle whose mass follows the potential, m = m₀(1 + sU/c²), the c → ∞ Lagrangian is ½m₀v² + (1 − s)m₀U: each species falls with its own coupling, a = −(1 − s)GM/r², and the difference of two species is (s_A − s_B)GM/r², the L4 result. Standard Newton–Cartan theory is s = 0 (E7); for s ≠ 0 it needs a connection per species. | symbolic |
| L11 | **A singlet with a vacuum value and one seesaw neutrino meet F1 and F2 together.** With SEED's flow (m_t = 172.60 GeV, 0.05 eV) the conditions are met at κ = 0.069, y_N = 0.273 for λ_s = 0.1 and M_S = 10⁹ GeV; y_N is 0.274 at M_S = 10⁴ GeV and 0.260 at λ_s = 0.03. The pair of conditions fixes y_N = 0.27 ± 0.01, nearly independent of M_S, and the seesaw gives M_N = y_N²v²/(2m_ν): 4.5·10¹³ GeV for 0.05 eV, 2.3·10¹⁴ GeV for 0.01 eV. A conditional number, not a prediction. | numerical |
| L10 | **No self-coupling of the singlet lets one resident meet F2.** The portal coupling that meets F1 is 0.021, 0.037, 0.067 for λ_s = 0.01, 0.03, 0.1 (M_S = 10⁹ GeV), and β_λ(M_Pl) there is +7.1, +7.4, +8.7·10⁻⁵: positive and rising with λ_s. | numerical |
| L9 | **Free fall beats clocks, by 4·10⁵ (Model B).** From N5, the bound on d ln(v/Λ)/dU is 2.5·10⁻¹² from MICROSCOPE and 1.0·10⁻⁶ from the Yb⁺/Cs clock comparison. At the Earth's surface the shift of ln(v/Λ) sourced by the potential is below 1.7·10⁻²¹, three orders under the best clocks (10⁻¹⁸). Valid only for a field sourced by gravity. | numerical |
| L8 | **Model B follows from a coupling to the trace, with one condition.** A light scalar coupled to T as (φ/M_\*)T gives φ = −M/(4πM_\* r) around a static mass, so the shift of ln m is −d f U with d = 2M_Pl²/M_\*². The shape (φ ∝ U, with the factor c⁻² of U) is forced. The amplitude is not: "no gravity, no objectivity" (L4) holds only if M_\* is tied to M_Pl (M_\* = αM_Pl, d = 2/α²). For an independent M_\* the field survives G → 0 as a fifth force. | symbolic |
| L7 | **What can fill the desert edge** (DESSERT P10 reproduced with SEED's flow). A boson with a vacuum value, a jump δ in λ at m_ρ, meets F1 for δ = 0.0112 at 10⁸ GeV to 0.0116 at the instability scale 4·10¹⁰ GeV (m_t = 172.60 GeV). At every such point β_λ(M_Pl) = +6.95·10⁻⁵, against +16.7·10⁻⁵ in the Standard Model: F2 is missed by the same amount whatever the mass, so it fixes no mass. | numerical |
| L6 | **The gap in every cube model.** A quantum corner is a flow in the renormalisation scale μ (change 5), not a point. The edge from QFT to quantum gravity is the desert from v to M_Pl = √(ħc/G), 16.7 decades, which SEED runs and DESSERT meters. Its far end carries O4. Its length diverges as G → 0, so O4 exists only where ħ, G and 1/c are all non-zero. | symbolic |
| H11 | **Ours.** What is objective at the singular ends, by change 5: H10's residual rises with ln(cutoff) (+0.884 at 10¹²⁰, +0.916 at 10²⁴⁰) but stays below the largest Λ for which the history still recollapses (0.985 in the example). The bound Λ_res < Λ_edge does not depend on the cutoff; the value does. | numerical |
| H12 | **The cutoff replaced by physics, in one model.** With the effective bounce H² = (ρ/3)(1 − ρ/ρ_c) (loop quantum cosmology, imported), kination through the bounce contributes exactly what a hard cutoff at 4ρ_c contributes, up to O(ρ/ρ_c). So H10 and H11 hold with ρ_cut = 4ρ_c, and the cutoff becomes a physical density. This takes Λ = κ⟨T⟩/4, assuming that the bounce term, written with the metric and Planck mass of Kaloper and Padilla's action, depends on neither Λ nor λ, and that matter loops give a small part of that Planck mass. The form ⟨R⟩ = 0 then differs: for a fluid, with Λ outside the bounce factor, ⟨R⟩ − (4Λ − κ⟨T⟩) = 2(1+3w)κ⟨ρ²⟩/ρ_c (with Λ inside, the same up to order Λ/ρ_c), and for a kination bounce the integral of this over 4-volume does not depend on ρ_c. Open: a repeating bounce makes the total 4-volume infinite, which the global form does not allow. | symbolic |
| H13 | **Ours, numerical.** Going back from the turnaround, the bang end is kinetic: with up to 88 % of the turnaround density in the potential (m²φ²/2), the kinetic fraction at 10¹⁰ is above 0.9998. Slow roll attracts forward and repels backward. So a history that starts potential-dominated, as Kaloper and Padilla assume, must start exactly on the slow-roll trajectory or without a singular bang; otherwise H10's logarithm at the bang is there. | numerical |
| F1 | Any positive density can be set to 1 by a change of coordinates (Jacobian = ρ): one scale alone is a locally absolute structure, without local content. | symbolic |
| F2 | A ratio of two scales is a scalar: invariant under common changes of units, pulled back by coordinates; a non-constant ratio cannot be made constant. | symbolic |
| F3 | With ħ, c, G, v, Λ_QCD the dimension matrix has rank 3: exactly two dimensionless ratios, v/M_Pl and Λ_QCD/M_Pl, are fixed constants of the Standard Model with gravity. | symbolic |
| P1 | For a point particle in any motion the space integral of −T is m dτ/dt; over time, ∫(−T) d⁴x = m τ: accumulated scale breaking is mass times proper time, ħ times the Compton phase. | symbolic |
| P2 | For a gas it is Σ mᵢτᵢ: the total number of Compton ticks times h, independent of coordinates. For a gas held in a box (flat space, no self-gravity) this counts the particles only: their space integral of −T is E_gas − 3pV, and the walls carry the remaining 3pV beyond their own energy, so the closed box reads its whole energy (E6). | symbolic |
| P3 | A massless particle contributes zero for every trajectory. | symbolic |
| A1 | If a mass comes from dimensional transmutation, M = −β(g) ∂M/∂g: all of it is the β-function term of the trace. | symbolic |
| A2 | For m = aΛ + bv the anomaly term returns aΛ and the classical mass term bv: the two origins of S2 are the quantum and classical parts of the trace (O3). | symbolic |
| A3 | A plasma with p = T⁴F(g(T)) has trace ε − 3p = T⁴ β(g) F′(g): without rest masses scale is still broken, at the rate of the running. | symbolic |
| N1 | Our two-origin model is the dilaton framework of Damour and Donoghue 2010 with α fixed and every fermion mass following v: f_A − f_B equals their charge difference (their Table 1 reproduced to 0.2 %). At fixed high-energy couplings α would itself move by about 1.9 × 10⁻³ of the relative change of v (one loop, good to some tens of per cent), so fixed α is a good but not an exact premise. | symbolic + gate |
| N2 | MICROSCOPE: the ratio v/Λ_QCD follows the Newtonian potential at a rate below 2.5 × 10⁻¹² per unit potential. | numerical |
| N3 | The same bound as a shift: ln(v/Λ) differs from its value far away by less than 1.7 × 10⁻²¹ at the Earth's surface and 2.4 × 10⁻²⁰ in the Sun's potential at 1 au. | numerical |
| N4 | A 2 % shift of v/Λ since recombination with a field excursion of one reduced Planck mass needs its universal coupling (Damour and Donoghue's d_g*) below 8.7 × 10⁻¹¹, a cancellation to 3.3 × 10⁻⁸. *Noted (2026-12-25): this condition is necessary, not sufficient. MICROSCOPE requires the Earth's full charge α_E = d_g + Q_E (d_h − d_g), Q_E ≈ 0.081, to be tuned to about zero. The Sun is hydrogen and helium, so its charge is then still about −0.03 (d_h − d_g), and at N4's 2 % free fall toward the Sun (torsion balance, arXiv:1207.2442 and Ross et al. 2026, arXiv:2602.02815; lunar laser ranging, arXiv:1710.09167) exceeds its limits by 1 to 4 × 10⁵ in η. The shift per unit field excursion must be below about 3 × 10⁻⁵ per reduced Planck mass (3.3 × 10⁻⁵ from the strongest single limit, 3.1 × 10⁻⁵ from the joint fit), against N4's 2 × 10⁻². Assumed: linear coupling, α and Yukawa couplings fixed, a range well above the Earth–Sun distance, no screening; round-number compositions of the Sun, Earth and Moon, and Damour and Donoghue's nuclear charges. A hidden sector that this text does not specify, including the field's own decay products, is not covered. This is our combination of published limits (`n4_solar_source` in `proofs/core_numbers.py`; EUREKA R468, R470, R473, R478); no printed limit for this case was found, in a search that was not exhaustive. The quadratic case (N12) is not covered.* | numerical, conditional |
| N5 | Bounds on ln(v/Λ) epoch by epoch: clocks today < 1.04 × 10⁻¹⁶ per year (from the Yb⁺/Cs frequency ratio at fixed α and Yukawa couplings), quasars (z 2 to 4) < 5.3 × 10⁻⁶, CMB + BAO (z 1100) < 1.9 × 10⁻². Between today and the quasars, [bridges.md](#ch-bridges) has two more points: methanol (z = 0.89) < 4.2 × 10⁻⁷ and the Oklo reactor (1.8 billion years ago) < 4 × 10⁻⁹, the second for the u and d quarks only, for a shift that does not oscillate, and taking the solution with no shift (another allows about 1 × 10⁻⁸); with the strange quark, our reading of the literature (EUREKA R438 and R458, outside this repository; not computed here) is a range of about 10⁻¹⁰ to 10⁻⁸, with no rigorous upper limit and no established sign. As an average rate since then the u, d Oklo number is less than 2.2 × 10⁻¹⁸ per year, 47 times below the clock bound; it is not a measurement of today's rate. The clock and quasar numbers take the proton's quark-mass share from the u and d quarks only; with the strange quark they weaken by 5 to 7 % (bridges.md). | arithmetic on published bounds |
| N6 | **Ours, as a calculation.** The ²²⁹Th/⁸⁷Sr frequency ratio, measured to 1.06 × 10⁻¹² (Zhang et al. 2024), responds to v/Λ_QCD with a coefficient K_q whose sign and size are not established. The value used below, K_q = −1.19 × 10⁴ (Fadeev, Berengut and Flambaum, arXiv:2112.13195, Table I), was computed from K_α = −0.82 × 10⁴, since revised (Beeks et al., arXiv:2407.17300: 5900(2300); Baruch et al., arXiv:2611.21807: not reliably determined in their model); published estimates of \|K_q\| run from about 10⁴ to 1.5 × 10⁵, without the strange quark. With the superseded value, a repeat of that measurement about 2.4 years later would reach N5's drift bound, provided its systematic uncertainty, which the authors have not yet given, stays at that level; this time scales as 1/\|K_q\|, the span for a trend fit given next roughly as \|K_q\|^(−2/3) at fixed cadence, and neither is established. This is a scenario of a single-point repeat at the 2024 precision; a trend fitted to a series, such as the 2025 data of Ooi et al. (SIRA D106), needs about 7 to 13 months of span (scaled to the new bound, not refitted) at that cadence. The two are different scenarios, not a contradiction (SIRA note research/notes/E131-forecast.md, 2026-12-16). At 10⁻¹⁵, if \|K_α\| is of order 10³ or more, the limit is set by the present bound on the drift of α times \|K_α/K_q\|; neither coefficient is established, so no figure is given (the superseded pair gave 2.2 × 10⁻¹⁸ per year). To go further, α must be measured in the same comparison. All trend bounds and ratios to N5 in the follow-up below use the superseded K_q and scale as 1/\|K_q\|, and whether a longer baseline is needed depends on it. **Follow-up 2026-12-16 (SIRA B108, corrected the same day):** a first repeat in the same lab already exists. Ooi et al. (arXiv:2507.01180, read) give a standard error of 280 Hz (1.4 × 10⁻¹³) on the mean frequency at 195 K over four months, with no systematic drift against ⁸⁷Sr; the Nature version (2026, by search) gives 220 Hz over seven months. A standard error of a mean is not a drift bound. A trend over the same span is about 3.5 times less well determined, which gives a 2σ bound on ln(v/Λ_QCD) of about 2.4 × 10⁻¹⁶ per year (1.1 × 10⁻¹⁶ for the Nature figure), 2.3 and about 1.1 times weaker than N5. With the superseded K_q, a longer baseline is needed. A fit by eye to the eight plotted points of their Figure 4a (SIRA B109) gives 3.3 × 10⁻¹⁶ per year, 3.2 times weaker than N5, and confirms the factor of 3.5 between the trend and the mean. A fit to the published ν(t) would replace these estimates. **Search level:** a 2026 review (arXiv:2606.26600) quotes the Yb⁺ E3/E2 limit on the drift of α as 1.8(2.5) × 10⁻¹⁹ per year, about 5 times below the α limit used above (6.8 × 10⁻¹⁹ against 3.2 × 10⁻¹⁸ per year at 2σ); the converted limit on v/Λ_QCD scales as \|K_α/K_q\| and stays below N5 (1.04 × 10⁻¹⁶ per year) unless \|K_q\| is much smaller than \|K_α\|. | numerical |
| N7 | **A calculation of a known kind, for a coupling linear in the field (for a quadratic coupling see N12).** A free massive field carrying ln(v/Λ_QCD) cannot shift it by more than about 2 to 3 × 10⁻⁶ between recombination and today without exceeding N5's drift bound, whatever its mass. If it oscillates since recombination, the bound is exact: ≤ 2.3 × 10⁻⁶ at m = H_rec, falling as 1/m. If it starts later, or still rolls, the estimates are 2.7 × 10⁻⁶ and 1.4 × 10⁻⁶. A shift of order 10⁻², the level the CMB tests, needs a field whose motion stops faster than Hubble friction can stop it (N4 prices one). | numerical |
| N8 | **Ours, as a general bound for linear damped motion.** If after recombination the field's amplitude falls as a^(−p) and it moves today at angular frequency ω₀, then Δ < drift × (1+z)^p / ω₀. This bounds the amplitude of the drift; for an oscillating field, a measurement taken near a turning point sees less. A shift of 10⁻² with ω₀ = H₀ needs p ≥ 1.26. The free field has p = 3/2 but ω₀ ≥ H_rec, so it fails. The attractor of Damour and Nordtvedt (imported) has p = 3/4, and with β = 1 it allows Δ < 3.0 × 10⁻⁴, so it fails too. A shift of order 10⁻² therefore needs energy to leave the field, by decay into radiation or particles; no such model is here. **Corrected 2026-12-16 (SIRA R178, M179): this holds only for a linear coupling.** A coupling quadratic in the field (δv ∝ φ², the axi-Higgs model of Fung et al. 2021, arXiv:2102.11257) makes the observable fall as a⁻³ and oscillate at 2m, and a shift of 10⁻² then needs no decay: see N12. N9 to N11 hold for a linear coupling only. | symbolic, numerical |
| N9 | **Ours, an estimate.** A field that also decays can carry a shift of 10⁻² since recombination past today's drift bound if its lifetime lies between about 3.7 × 10⁵ and 8.2 × 10⁸ years (m = H_rec). The quasar epoch then sees at most 1.4 × 10⁻⁶, below its bound. The decay products are not checked: their energy depends on the field's coupling, which N2 bounds only in combination (N4). *Noted (2026-12-25): the coupling such a field needs is bounded by free fall toward the Sun (notes at N4 and N10).* | numerical |
| N10 | **Ours, an estimate.** N9's field decays like a fraction of dark matter. Planck allows at most 3.8 % of the dark matter to decay between recombination and today (Poulin, Serpico and Lesgourgues 2016, read). For a shift of 10⁻² this needs the field's coupling per reduced Planck mass d > 0.026 (m/H_rec) (0.037 in Damour and Donoghue's unit). With N4, its universal coupling must then cancel to about 2 × 10⁻⁸. That is the full price of a percent-level shift since recombination. *Noted (2026-12-25): this price cannot be paid. The floor d > 0.026 per reduced Planck mass is about 800 times the free-fall limit (about 3 × 10⁻⁵), whatever the field excursion, because tuning the Earth's charge to zero leaves the Sun's (see the note at N4, with its premises). For a decaying field, free fall and this energy bound together do not exclude a shift up to about 1 × 10⁻⁵; no consistent model of one is shown.* | numerical |
| N11 | **Ours, an order-of-magnitude estimate.** A field that decays through gravity (Γ ≈ m³/64πM_Pl², the standard estimate for a modulus) decays 97 to 111 orders of magnitude too slowly for N9, across N9's range of masses. So the field of N9 and N10 cannot be a dilaton or a modulus. It needs an invisible decay into a hidden sector with a coupling not suppressed by M_Pl. | numerical |
| N12 | **Ours as a restatement, with the exponent made explicit (SIRA M179, `proofs/quadratic_field.py`, 16 tests; prior art: Fung et al. 2021, Luu 2022, arXiv:2102.11257, 2111.01347, read as text; corrected after the independent review SIRA V185).** If the field's coupling to v is quadratic, δv = Cφ²/(2M_Pl²), the shift falls as a⁻³ after the onset H = m/ξ (ξ = 1 to 3) and oscillates at 2m, so N5's drift bound allows δv_rec ≤ drift·(1+z_osc)³/m, where N7's linear coupling gives (1+z_osc)^(3/2). ξ is not free for a free field: φ̈ + 3Hφ̇ + m²φ = 0 gives ξ = 3/2 exactly in the matter era (envelope φ_ini·sin(mt)/(mt); proposition QF6) and 1.51 to 1.55 in flat ΛCDM by numerical integration. For δv_rec = 1 % the allowed masses are then **7.4·10⁻³⁰ to 5.1·10⁻²⁹ eV** (a factor 6.9; the upper edge is soft, the field is already rolling at recombination). A sudden switch with ξ = 1 (3.2·10⁻³⁰ to 3.4·10⁻²⁹) or ξ = 3 (3.1·10⁻²⁹ to 1.0·10⁻²⁸), the range used by Fung et al. and Luu, only brackets it; none for ξ ≥ 8.6. The lower edge saturates the clock drift bound; inside the window the drift today is 0.18 of the bound at the upper edge; the quasar bound holds by a factor 128. The field's share of the matter, x = ξ²δv/(3C), must stay below 3 % (from Fung et al.'s refs on ultralight axions, 95 %, stated for 10⁻³⁰ to 10⁻²⁹ eV; they say it can be relaxed in this model), so C ≥ 0.25: φ_ini = 0.28 M_Pl. **Not computed, and not shown to pass:** the equivalence-principle bound (an order-of-magnitude estimate by the reviewer puts it 3 to 6 times above N2's bound, uncertain by a factor of a few; SIRA M187), oscillation during recombination, big bang nucleosynthesis (SIRA M180: the same shift at BBN is 1.2σ from the BBN window alone and 3.3σ from the BBN+CMB value of Feng et al., which uses other CMB data). A trend bound b on the drift excludes only the phases with \|sin 2θ\| > b/A, so closing the window by a trend measurement needs b of about 0.08 of the envelope. *Noted (2026-12-25): the field is treated as free. Cosmic matter adds to its mass squared 3CH₀²Σ(c + f_X)Ω_X/a³, where c = d ln(Λ_QCD/M_Pl)/du, f_X = d ln(m_X/Λ_QCD)/du for matter of kind X and u = ln(v/Λ_QCD); for cosmic baryons f is about 0.048 from the u and d quarks and about 0.09 to 0.11 with the strange quark. With baryons only and C > 0, at the free window's masses, today's envelope is lower than the free one by 2 % or less (about 4 % or less with the strange quark) for c = 0 and C = 0.25; for c = 2/7 by 7 to 12 % (8 to 14 %) at C = 0.25 and 27 to 42 % (30 to 47 %) at C = 1, and the lower mass edge moves down. If dark matter shares the coupling the effect is several times larger. The vacuum-energy mass of a field coupled to v is assumed cancelled (EUREKA R463, R466, R471, R486, R489).* *Noted (2026-12-25): computed in `proofs/quadratic_medium.py`, which corrects two upper ends with the strange quark: read 15 % for 14 % and 48 % for 47 %.* *Noted (2026-12-25): the shift at nucleosynthesis is not the one at recombination. The electron-positron plasma lowers the field during annihilation; for C = 0.25 and c = 0 the shift at nucleosynthesis is 1.1 to 1.3 times the value left afterwards. For a frozen value of 1 %, as δv_rec is used in this row, and with the BBN window's quoted interval read as 1σ, 1.2σ becomes about 1.4 to 1.7σ. If 1 % is instead the value at z = 1100, then near the upper mass edge, where the field has rolled to about 0.73 of the frozen value, it is about 2.0 to 2.4σ. The 3.3σ figure was not recomputed. This weakens agreement and excludes nothing; a time-dependent v was not run through a nucleosynthesis code (EUREKA R469, R471).* *Noted (2026-12-25): computed in `proofs/quadratic_medium.py` (the 3.3σ figure is not).* *Noted (2026-12-25): C ≥ 0.25 rests on the older 3 %. So the figures at C = 0.25 in the notes above, including 1.4 to 1.7σ, are for a coupling the newer limits exclude and understate the effect at nucleosynthesis. The limit adopted here, for a field with a free early electron mass, is about 0.85 % of all matter (95 %, Planck 2018 with SDSS BAO, arXiv:2405.10358; about 1.3 % with Planck alone). A frozen 1 % then needs C of about 0.9 to 1.2 for c = 0 and 0.7 to 0.9 for c = 2/7; on the loosest reading found, 2 % of cold dark matter (arXiv:2502.04432), C = 0.25 is still too small. At that least C, with u and d quarks and uncoupled dark matter, a 1 % shift passes free fall and clocks today for 11 to 77 % of the unknown phases (c = 0) or 7 to 38 % (c = 2/7), from the lower to the upper edge. This share states ignorance, not a probability, and some phases always pass by construction. Every phase passes only for frozen shifts below 0.16 to 0.93 % (c = 0) or 0.08 to 0.49 % (c = 2/7), at the least C for that shift. For c = 0 the shift during nucleosynthesis is then at least 1.6 to 1.9 % at that least C (ideal-gas estimate, not a network calculation), which the helium value of arXiv:2601.22238 disfavours (above its 95 % range with each of three published responses; helium only, linear arithmetic, EUREKA R496); older or other helium values allow it. The window of Feng et al. used here holds Λ_QCD fixed and is not applied to c = 2/7; an analysis that lets Λ_QCD move with v (arXiv:2402.08626) was not converted. Computed in `proofs/quadratic_medium.py`; EUREKA R490 to R492, R495, R496.* *Noted (2026-12-25): a nucleosynthesis network was run with this field in EUREKA (R498, reviewed in R500), not here; it replaces the linear estimate for helium above. A shift of 1 % in ln(v/Λ_QCD) (for c = 2/7 that is 1.29 % in v at fixed Planck mass), frozen after electron-positron annihilation, at the least C, is **disfavoured by helium and deuterium but not excluded**, for c = 0 and for c = 2/7. With the helium value of arXiv:2601.22238 (0.2458 ± 0.0013) none of the three published sets of nuclear responses tried fits. Scanning the deuteron binding response d ln B_D/d ln m_q alone, a fit needs the NACRE II deuterium rates (with the PRIMAT rates there is none for c = 0 and only a narrow one for c = 2/7), a neutron-proton mass response mostly below the lowest published central value, and a deuteron response of about +0.4 to +1.3 for c = 0 (+0.7 to +1.1 at the upper mass edge) or −0.2 to +1.5 for c = 2/7. The main published estimates lie outside; one older one without the strange quark reaches the lower end for c = 2/7, and one positive value was not read off. With the Particle Data Group value (0.245 ± 0.003) one of the three sets fits, for a low neutron-proton input, except at the upper mass edge for c = 0. A frozen 0.5 % fits each of the helium values used for some computed inputs, over wide ranges with the older averages. The published deuteron responses differ in sign, so nucleosynthesis cannot decide this row until that response is known.* | numerical |
| D4 | With a scalar and a heavy neutrino, F1 and F2 are two equations in two free couplings with a non-singular Jacobian (det −8.5 × 10⁻⁴, condition number 101): they fix couplings and predict no observable. | numerical |

**Example for N1, not part of this theory.** A light scalar coupled to the Higgs mass term (Piazza and Pospelov 2010, arXiv:1003.2313) gives the two-origin model up to a shift of α of about 0.24 % of that of v/Λ_QCD (derived in EUREKA R348, outside this repository, from the relations of Dent, Stern and Wetterich 2008, arXiv:0808.0702; this agrees with N1's estimate of about 0.19 % of the change of v). A scalar coupled to gluons gives a shift of similar size and opposite sign. For the Higgs-coupled case an order-of-magnitude naturalness estimate in EUREKA R348 says that a drift visible to present clocks needs fine-tuning.

### What the proofs change

- **Einstein is recovered, and the edges are named (E1 to E6, H11).** General relativity is this theory with the scale ratios frozen and Λ measured. Every test of GR is passed wherever N2 and N5 hold and any universal scale field is within E8b. The theory departs from GR in one observable (O6) and, in its global form, one equation for Λ. At singularities the principle allows only a bound, not a value (H11).
- **O6 has measured bounds (N2, N5).** Non-universal scale breaking today is below 2.5 × 10⁻¹² per unit potential (free fall), 1.04 × 10⁻¹⁶ per year (clocks). The sharpest coming test is the ²²⁹Th nuclear clock: its frequency is expected to respond to v/Λ_QCD far more strongly than an atomic clock's, mixed with α; the sign and size of both coefficients are not established (K_q = −1.19 × 10⁴ of Fadeev, Berengut and Flambaum 2021 rests on a K_α since revised). For a field coupled linearly, a larger shift in the early universe is allowed only if it switches off by z ≈ 4 and its field has a universal coupling tuned to about 3 × 10⁻⁸ (N4). *Noted (2026-12-25): these conditions are not sufficient. Under the premises of the note at N4, free fall toward the Sun excludes a percent-level shift with an excursion up to about one reduced Planck mass, tuned or not.* A measurement above these numbers would not by itself end O6: it would be the effect O6 describes, and would replace the bound.

  **O6, the bounds in one table** (2σ unless stated; each number is computed in `proofs/core_numbers.py`):

  | Where | What is bounded | Bound | Id |
  |----------------------------|------------------|---------------------------------------------------|---------|
  | free fall, Ti–Pt (MICROSCOPE) | d ln(v/Λ_QCD) per unit potential | 2.5 × 10⁻¹² | N2 |
  | clocks, Yb⁺ against Cs | drift of ln(v/Λ_QCD) today | 1.04 × 10⁻¹⁶ per year | N5 |
  | ²²⁹Th against ⁸⁷Sr (coming) | the same drift | time to reach N5 not established: it scales as 1/abs(K_q), and the sign and size of K_q are not established (see N6) | N6 |
  | quasar H₂, z = 2 to 4.2 (3σ) | total shift | 5.3 × 10⁻⁶ | N5 |
  | methanol, z = 0.89 (one sight line) | total shift | 4.2 × 10⁻⁷ | N5 |
  | Oklo ¹⁴⁹Sm resonance, 1.8 billion years (u, d response only, no oscillation, solution with no shift) | net change since then | 4 × 10⁻⁹ | N5 |
  | CMB with BAO, z ≈ 1100 | total shift (m_e alone varied) | 1.9 × 10⁻² | N5 |
  | a free field, linear coupling (quadratic: N12) | shift since recombination | about 2 to 3 × 10⁻⁶ | N7 |
  | a decaying field | shift of 10⁻² since recombination | allowed for lifetimes 0.37 Myr to 0.8 Gyr, coupling d > 0.026 per reduced Planck mass, universal coupling cancelled to about 2 × 10⁻⁸; decay through gravity is ~100 orders of magnitude too slow, so a hidden sector is needed. *Noted (2026-12-25): the window follows from drift and decay alone. The coupling it needs for 10⁻² is excluded by free fall toward the Sun, unless the unspecified hidden sector, decay products included, screens the field (note at N4).* | N9, N10, N4, N11 |

  ![O6 against observation: each bound is computed in proofs/core_numbers.py. A linearly coupled free field cannot shift v/Λ_QCD since recombination by more than N7 allows; with that coupling a percent-level shift needs a field that decays invisibly.](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/o6-bounds.svg)

  *Noted (2026-12-25): in this figure and its caption, decay alone is not enough. The coupling a decaying field needs for a percent-level shift is excluded by free fall toward the Sun unless an unspecified hidden sector screens it (notes at N4 and N10).* *Noted (2026-12-25): the figure was redrawn; its line on the percent level now says this. The caption in its alternative text is kept as it was.*

- **What would count against the two-origin model.** A set of measured clock drifts and limits, at least one of them a detected drift, that no single drift of ln(v/Λ_QCD) explains with the log-slopes of E7 and each clock's calculated nuclear sensitivities, or a set of free-fall differences that no single gradient of ln(v/Λ_QCD) explains with the differences of S2 and S3. A drift of α larger than the small induced one of N1 would count against the premise that α is fixed. One drift of a ratio that depends on v/Λ_QCD tests nothing by itself, since one value of the drift of ln(v/Λ_QCD) can fit it; a drift between two optical clocks would be a drift of α. This tests the known assumption that only v/Λ_QCD moves, not anything particular to this theory.
- **O6 is a theorem, in a stated model.** If mass has two origins, everything that matter clocks and free fall can compare about "time carried by matter" is one field, ln(v/Λ_QCD), multiplied by one difference, f_A − f_B. This is the testable core: a bound on free fall (MICROSCOPE) and a bound on clock ratios are bounds on the same quantity (S2, S3).
- **O4 predicts less than it seemed.** In the Standard Model alone F1 gives a top mass (SEED's row E1) and F2 then fails by a small, non-zero amount (D3). With new fields, F1 and F2 can always be met by choosing two couplings (D4). The foundation becomes a prediction only with a third, independent condition. *Added 2026-12-08, from DESSERT:* D4's solution uses a Z2-odd portal scalar without a vacuum value at 1 TeV together with a heavy neutrino. DESSERT excludes the scalar of that class as a thermal relic by direct detection (a factor 19 to 25; P4, P9), and finds that heavy neutrinos push λ the wrong way (P3). The residents it allows, a singlet with a vacuum value (λ_hS ≈ 0.06, any mass from 1 TeV to M_Pl) and SMASH's threshold (10⁸ GeV to Λ_I), meet F1 and miss F2 by 7 σ_β (L7). So, among the residents studied one at a time (L11 meets both with two), **F1 can be met and F2 cannot; F2 fixes no mass.** Whether F2 must be required at all is open (DESSERT P9 says so).
- **The closure, read through the clock (C3).** Under global sequestering (ΔΛ = 0, the optional hypothesis) the cosmological constant is minus the Compton phase of all matter per unit 4-volume, times κħ/4, plus whatever the stiff ends of the history contribute. Its size over the history so far, 0.41 of the observed Λ, reproduces Lombriser's homogeneous estimate (C4), so the coincidence "matter ticks ≈ 1/(Λ l_P²)" (mass-confusion C-0002) is a known consequence of averaging the trace. The sign depends on three things. Fluids with p ≤ ρ/3 give a negative residual (Avelino; H7). A light scalar rolling into the singularities gives a positive one at a Planck cutoff (H10). Lombriser's positive value belongs to the branch where Λ is free (C5). What is ours is the reading of ⟨T⟩ as Compton phase, and H10.
- **The measured flatness leaves almost nothing for the residual Λ (H8, H10).** Under the global choice, if the transient has decayed before the turnaround, the residual is smaller than 0.42 % of the observed Λ. It is negative for fluids with p ≤ ρ/3. With a light scalar rolling into the singularities it is positive (H10), and then its sign depends on the Planck cutoff. A dark energy that is still exactly constant when the expansion stops would refute the global form, although no present observation can show this.
- **With ΔΛ = 0, space must be closed (H1 to H6).** In a uniform universe no finite history that starts expanding, ends contracting and satisfies the closure with ΔΛ = 0 can be flat or open, for any matter, as long as Einstein's equation holds, so that the closure means ⟨R⟩ = 0. This follows from an identity that is not among the programs in `proofs/`: from R = 6(ä/a + ȧ²/a² + k/a²), ∫a³R dt = 6(a²ȧ at the end minus a²ȧ at the start) + 6∫a(k − ȧ²) dt, which is negative when k ≤ 0 (at a singularity or a cut the end values are taken as limits), so ⟨R⟩ = 0 is impossible. H5 gives the exact ratio for flat constant-w fluids, H6 the numerical value for open dust. This corrects a sentence of Kaloper and Padilla 2014, who assert existence for k ≤ 0; their own conclusion that the universe must be spatially closed is thereby made necessary rather than optional. The closed solutions are Avelino's (2014). A history must produce the Λ that shapes it. With dust this fails for flat space for every Λ, and has exactly one solution for closed space. Refutable: a secure measurement that the whole space is open (Ω_K > 0) would end the optional hypothesis ΔΛ = 0; a flat value can only be approached. Radiation (H4) and a light scalar (H10, still in a closed universe) do not change this.
- **The "desert without ticking" is corrected (A3).** With v = 0 the trace of free particles vanishes, but an interacting plasma still breaks scale through running: ε − 3p ∝ β. Only a free gas or a theory at a fixed point is traceless.
- **Light and matter read different parts of the metric (E8 to E10).** Matter reads the rate field N, light reads the optical geometry. A universal scale variation acts on matter and not on light, so the measured light deflection bounds it: at most 1.25 × 10⁻⁵ of the Sun's potential (E8b). The clock ratio between two places inside matter follows from pressure and energy density alone; the part of a clock ratio that crosses vacuum does not (E9). The trace integral of a self-gravitating body is Mc² − 6∫PN dV, not Mc² (E10). Time can be given to matter, but space cannot be emptied: it keeps the optical geometry, which fixes the causal order without any clock and which matter curves (E8c). In an expanding universe light sees flat space; the cosmological redshift is the ratio of the scale of matter between observation and emission (E11).
- **One number from the conversation is corrected.** The epoch at which the Standard Model's λ crosses zero (T = 4.5 × 10¹⁰ GeV) is 1.2 × 10⁻²⁸ s, not 10⁻²⁷ s (D1).

## What is not proved, and may be wrong

- **That the principle has content (partly settled by F1 to F3).** In the language of absolute structures (Anderson, Friedman; Giulini 2007, read in full), a single scale is locally absolute (F1) and only ratios of scales can be dynamical (F2). Stated as a selection rule, "no absolute structure except the causal class", the principle requires v/M_Pl and Λ_QCD/M_Pl to be values of fields: a definite demand on the theory's content. But the demand cannot be refuted by a null result, since a field may couple arbitrarily weakly (Kretschmann's objection in a new place). What can be tested is O6: one number, ln(v/Λ_QCD), behind matter clocks and free fall (S2, S3); N2 and N5 bound it.
- **The anomaly beyond one loop and one scale** (A1 to A3 use the one-loop flow and a single coupling), and the extension of the unit convention to quantum fields (time-matters D3-015 leaves fields outside its claim).
- **O2 for quantum fields and quantum bound states**: it is proved for classical isolated bodies of bounded size (finite-time E6); P1 to P3 give the particle-by-particle statement for point matter in any motion, E6 the case of stationary classical bound systems (the clock reads the total mass), E6b for non-relativistic hydrogen in an energy eigenstate, and E6d for the Dirac electron in a Coulomb field. It is not proved for a field in a general quantum state.
- **Sequestering itself, and which version**: C1 to C4 and H1 to H8 hold in the global reformulation (or the local one with ΔΛ = 0), which needs a history finite in space-time: a closed space and a future collapse. Whether the world is like that is not shown. The theory takes the local form; the global one is its optional hypothesis (C5), with one test today: the whole space is not open. Its consequences are refutable: a measured Ω_K > 0 (open space), or a dark energy still constant when the expansion stops, ends it.
- **H8's assumption**: the transient dark energy must have decayed before the turnaround. No natural model of today's acceleration that satisfies the global version has been found. A history with one ordinary scalar field that satisfies it and matches today can be written down, but its potential is read off from that history (EUREKA R336, not in this repository); a straight-line potential cannot do it in a uniform closed universe with radiation, dust and that one non-interacting field, today's measured matter share and curvature of at most 0.0031 (EUREKA R335; Ferreira and Avelino reported this first). H10's scalar is not such a model: it is subdominant at the turnaround (1.5 % of the density there). H10 shows only that such a field is allowed and what it does to the sign. With a Planck-scale cutoff the self-consistent residual Λ is then positive, about 0.88 k/a²_max, and H8's bound tightens to below 0.13 % of the observed Λ. The sign of the residual depends logarithmically on the cutoff, i.e. on Planck physics. Other transients (a component that decays into dust or radiation) are not yet computed. An ekpyrotic potential (w > 1) is excluded by the dominant energy condition, which Kaloper and Padilla assume.
- **H5 against Kaloper and Padilla 2014**: our exact result contradicts one sentence of theirs (existence for k ≤ 0). No prior statement of H5 was found. Their group later requires compact spatial sections (D'Amico et al. 2017). H5 and H6 do not depend on the topology, so they say more: a compact space with k ≤ 0, a flat torus for instance, is not enough for ordinary fluids (review.md, R11).
- **The singular ends**: the residual Λ is objective only as a bound (H11). In one model the cutoff is physics: an effective bounce acts as a cutoff at 4ρ_c (H12). Whether the world bounces, and how a repeating bounce fits a finite 4-volume, is not shown.
- **Which form of O5**: local as the base, global as a named option. Both are laid out in [decision-o5.md](#ch-decision-o5).
- **The reach of E8 to E11** (added 2026-12-16). They are statements about static metrics, the weak field, the Schwarzschild exterior and flat FRW.
  - f is the share of a universal, composition-independent scale variation that acts as a conformal factor. A screened or scale-dependent slip, as in modified-gravity models, is not covered; on cluster scales it is degenerate with non-thermal pressure (SIRA S84).
  - The Cassini number is used at the level of a search summary, and a published critique of its error budget would weaken E8b about fivefold.
  - E8c's curvature is first order. E9b assumes one species at zero temperature.
- **How the strong scale follows v** (*added 2026-12-25*): the number c = d ln(Λ_QCD/M_Pl) / d ln(v/Λ_QCD) says whether Λ_QCD moves when v/Λ_QCD does. The theory does not fix it. c = 0 means that v alone moves; c = 2/7 is what a high-scale QCD coupling held fixed gives at one loop. The measurements used here do not choose between them (N12). By the author's decision c stays open, and results that depend on it are given for both values.
- **The hierarchy v/M_Pl**: an input everywhere; new heavy fields make it worse (naturalness).
- **Dynamics of general relativity, the limiting speed, three dimensions**: none of the sibling projects derives them.
- **An arrow of time from the irreversibility of renormalisation-group flow**: the a-theorem orders theories by scale, not states by time; as stated it inherits its asymmetry from the expansion.

## Rules

Assumed and derived are kept apart. A negative result is kept. Nothing is called new without a literature search that is described. No parameter is introduced only to fit an expected result. A number in these chapters comes from a proposition in `proofs/`, or is quoted with its source when it comes from outside this repository; the suite checks the ones from `proofs/` that are quoted in prose.


# What would refute it {#ch-refute}

**Status: a summary, 2026-12-25.** It adds no result. Each line rests on a row of [theory.md](#ch-theory) or on [decision-o5.md](#ch-decision-o5), with the premises given there. The improvement factors below the table come from EUREKA R492 and R496 and are not computed here. Checked by separate AI workers only; no physicist has read it.

The selection rule itself ("no absolute structure except the causal class") is a way of choosing theories. No single measurement refutes it. The theory does not say that v/Λ_QCD changes. The first row below tests the known assumption that only v/Λ_QCD moves, not anything particular to this theory. The next two rows are possibilities the theory leaves open, and excluding them does not refute it. The global closure is an optional hypothesis.

| What is stated or left open | What would count against it | Where it stands | Row |
|------------------|-------------------------------------|------------------------------------------|---------|
| Matter clocks and free fall compare only one quantity, ln(v/Λ_QCD), with α and the Yukawa couplings fixed | a detected drift or free-fall difference, together with other measurements, that no single change of ln(v/Λ_QCD) fits; or a drift of α larger than the small induced one of N1 (seen, for instance, between two optical clocks) | nothing detected: below 2.5 × 10⁻¹² per unit potential, below 1.04 × 10⁻¹⁶ per year | S2, S3, N1, N2, N5 |
| A **linear**, long-range, unscreened field shifted v/Λ_QCD by about 1 % since recombination | clocks and free fall toward the Sun | **excluded**, with α and the Yukawa couplings fixed: a free field by the clock drift bound (N7, at most about 3 × 10⁻⁶); a field that moves by about one reduced Planck mass by free fall toward the Sun (more than 10⁴ times over the limit). Not covered: screening by an unspecified hidden sector and, without decay, excursions of some hundreds of Planck masses | N4, N7, N10 |
| A **quadratic** field shifted v/Λ_QCD by 1 % and still oscillates | a measurement that excludes a 1 % shift at recombination; or a nucleosynthesis calculation with this field, for every allowed C, that contradicts the measured helium and deuterium (for c = 2/7 with Λ_QCD changing too). A tighter limit on the field's share of matter would add pressure but would not by itself refute it | **not excluded**, under pressure: a nucleosynthesis calculation (last note of N12) disfavours it for c = 0 and for c = 2/7, but the answer depends on how the binding of the deuteron responds to the quark masses, which is not known even in sign, and on the helium value and reaction rates used | N12 |
| The global closure, ΔΛ = 0 (an optional hypothesis) | open space: a measured Ω_K > 0 beyond errors; a dark energy that never ends would count against it too, but no finite record can show that | not refuted; some data lean toward open space, by about 2σ with a constant dark energy and within 1σ with it free | H1 to H8, [O5](#ch-decision-o5) |
| The local closure (the base) | nothing: it is an accounting identity | not testable | C5 |

**What cannot decide the quadratic field.** Free fall and clocks today depend on an unknown phase of the oscillation. Near a zero of the field both effects vanish together, so some phases always pass. To leave less than 5 % of the phases for a 1 % shift at the least allowed coupling, free fall would have to improve by a factor of about 150 (c = 0) or 50 (c = 2/7) with the clocks as they are, or the clocks by about 35 to 50 with free fall as it is. A passed test is therefore no support for the field. Nucleosynthesis does not depend on that phase. To decide, it needs at least three things: the response of the deuteron binding to the quark masses, with its sign and error; a second helium measurement about as precise as the newest one; and agreement between the published sets of deuterium reaction rates.

**What would support a changing v/Λ_QCD.** A drift, or free-fall differences, seen with at least two probes of different known sensitivity and fitted by one number. This would support the assumption that only v/Λ_QCD moves, not this theory in particular. A shift of the electron mass at recombination alone would not be enough: it is one number from one probe, and a change of the electron Yukawa coupling would give it too.

**What is new here and what is not.** The mechanisms are known: scalar fields coupled to mass (Damour and Donoghue), the quadratic field (the axi-Higgs model of Fung et al.), the closure (Kaloper and Padilla's sequestering). The combinations of published limits at N4 and N12 are this project's own arithmetic; no search for them was exhaustive. The theory predicts no size for the shift, so a null result narrows it but cannot end it: a shift small enough passes every test.


# Correspondence: Einstein ↔ Objectivity {#ch-correspondence}

General relativity is the principle of objectivity for one change of description, the change of coordinates. It keeps the constants G, Λ and every particle mass fixed. The theory of objectivity adds four more changes: units, reference clock, labelling of a history, and renormalisation scale.

The two theories are not two languages for the same content: objectivity contains general relativity as a special case and says more in two places (O6, and O5 in its global form). Their relation is therefore a **correspondence**, in the sense of Bohr's correspondence principle: the new theory must give back the old one wherever the old one has been tested. This page has three parts. The **dictionary** (section 1) says how each statement of one theory reads in the other. The **correspondence limit** (section 2) is the condition under which the two make the same predictions: general relativity is the sector of objectivity in which changes 2 to 5 are frozen (E7). The **departures and edges** (sections 3 and 4) say where the theories differ, and where both are silent. Each row names the proposition that carries it; the propositions are in [`proofs/correspondence.py`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/correspondence.py) (E1 to E4) and the files the rows cite. Kinds of entry are kept apart: **proved** (a proposition fails if the statement is false), **identity** (true by definition, recorded for the dictionary), **imported**, **postulate** and **open**.

[Finite-time E6 note](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/moving-calorimeter.md) derives the endpoint correction for a changing classical apparatus and tests when the accumulated trace can decrease. The general clock interpretation remains open.

## 1. The dictionary

| Einstein (general relativity) | Objectivity | Standing |
|---------------|------------------------------------------------------------|--------------------------|
| A quantity is physical if it does not depend on the coordinates. | A quantity is objective if it does not depend on any of the five changes of description. GR's criterion is the first of the five. | definition |
| A solution with constants G, Λ and masses mᵢ. | A class of solutions related by a common change of units. Only the dimensionless invariants (Λ t², G m², m_A/m_B, …) are objective. | **proved**: the Friedmann case worked through (E1), the field equation for any metric (E1b on a general diagonal one, E1c in general); the counting is Buckingham's theorem (B2) |
| The metric g. | The causal class of g, plus a scale. The causal class is objective; a single scale is locally absolute and carries no local content (F1). | **proved** (F1, F2) |
| Free fall along a geodesic. | Free fall with a = −c²∇ ln m (S3). If m(x) is the same function for every body, this is a geodesic of Ω²g (E2): matter cannot tell a universal scale variation from a change of metric. The gravitational side is then a scalar-tensor theory, whose Jordan and Einstein frames are two descriptions of one theory. In the Einstein frame the units run with position: that is change 2 made local. | **proved** for the matter action (S3, E2); E2 itself is **known**: it is Dicke's 1962 argument that the frames are "physically equivalent provided that in the Einstein frame the units of time, length, mass, and derived quantities are allowed to scale", as presented by Faraoni and Nadeau, Phys. Rev. D 75, 023501 (2007), arXiv:gr-qc/0612075 (sections 1, 3.1 and the start of 3.2 read). They also note that in the Einstein frame every mass acquires a dependence on the scalar "for all forms of matter except conformal" matter, and that the frames "seem to be inequivalent at the quantum level". Ours is only placing it as change 2 made local |
| The equivalence principle (universality of free fall). | The statement that every scale ratio between kinds of matter is constant: f_A − f_B never multiplies a varying ln(v/Λ_QCD). Violation is O6. | **proved** in the two-origin model (S2, S3, E2); bounded by MICROSCOPE (N2) |
| Proper time τ along a worldline. | Accumulated scale breaking: ∫(−T)d⁴x = Σ mᵢτᵢ = ħΦ, where Φ is the Compton phase. One tick = h/(mc²). | **proved** for classical point matter (P1, P2); the conversion is an identity (E3) |
| A black hole evaporates in a time t_ev ∝ G²M³/(ħc⁴). | It lives 3840π (M₀/m_Pl)⁴ Compton ticks: the objective (unit-free) form of the lifetime. For any emission coefficient g it is S²/(64π²g), with S the Bekenstein–Hawking entropy. | **proved** from the imported loss law (E5); the scaling for any g (E5b); with the imported entropy (E5c) |
| Null worldlines have τ = 0. | A massless particle has T = 0 and adds nothing to the trace (P3). A null ray orders events (causal class) but has no proper time of its own. | **proved** (P3, T1, T3) |
| Light deflection and Shapiro delay, PPN γ = 1. | Light reads the optical geometry h of ds² = N²(−c²dt² + h), not the rate field N (E8). A universal scale variation acts on matter only and gives γ = 1 − 2f; Cassini bounds f ≤ 1.25 × 10⁻⁵ at 2σ (E8b). | **proved** (E8); the bound uses one measured number (E8b) |
| Space and time split as ds² = N²(−c²dt² + h). | The rate N is carried by matter (E9). The optical geometry h stays with space: it fixes the causal order with no clock, and matter curves it, R(h) = 32π(1 − f)Gρ/c² (E8c). | **proved** (E8c) |
| Photon sphere (3M) and innermost stable orbit (6M). | The photon sphere is a geodesic circle of the optical geometry h alone; the innermost stable orbit needs the rate field N, through the rest-mass term of a massive body (E8d). | **proved** (E8d) |
| Cosmological redshift, 1 + z = a_obs/a_em. | Flat FRW is conformally flat: light sees no expansion (Maxwell and null rays are those of Minkowski). The redshift is the ratio of the scale of matter at observation and at emission; expanding space and growing masses are two descriptions of one dimensionless number (E11; Wetterich 2013). | **proved** (E11) |
| Clock rates in a static star (g₀₀). | Inside matter the rate ratio is read from the ordered readings of pressure and energy density, d ln N = −dP/(ε + P); across vacuum only geometry, light or orbits read it (E9). In a cold star it is the inverse ratio of the energy per particle, μN = const (E9b, Klein 1949). | **proved** (E9, E9b) |
| The energy-momentum tensor T_μν. | Only its trace T is the "clock" part. The traceless part is what a scale-free (conformal) matter sector can carry: Maxwell in four dimensions is all traceless (T3). | **proved** for fluids, scalars and Maxwell (T1 to T3); quantum part from the anomaly (A1 to A3) |
| Λ, a constant of nature. | Λ = κ⟨T⟩/4 + ΔΛ. GR with any Λ is local sequestering with ΔΛ = Λ − κ⟨T⟩/4 (E4). The global form (ΔΛ = 0) is GR with one extra global equation. | **proved** (E4, C1, C5); the theory takes the local form; the global one is optional |
| Spatial curvature k, a free initial condition. | In the global form k > 0 is required (H5, H6). Its size bounds the residual Λ (H8). | **proved** under the global form |
| G (or M_Pl), a constant. | The unit. Every mass is read as m/M_Pl. Under sequestering this ratio is set by the history (G1 to G3). | **proved** (F3, G1 to G3) |
| v, Λ_QCD, the masses of the Standard Model: constants. | Ratios v/M_Pl and Λ_QCD/M_Pl, which the selection rule asks to be fields. GR is the sector where they are frozen: then every ratio of matter clocks is constant (E7). | the rule is a **postulate** (F4); the frozen sector is **proved** (E7); the observable part is O6 |
| Coordinate time t in cosmology. | A label (change 4). Only the order of records and ratios of rates are objective. | **imported** (time-matters D1, D5) |
| The renormalisation scale μ: not part of GR. | Change 5. A quantity that moves with the regulator (everything physical fixed) is not objective (B7). | **proved** (B6, B7) |

## 2. The correspondence limit: where the two theories agree exactly

The two theories make the same predictions wherever both of these hold:

1. the ratios v/M_Pl and Λ_QCD/M_Pl are constant in space and time (no O6 signal; E7: then every ratio of matter clocks is constant, and the condition is about objective ratios, not units);
2. Λ is treated as a measured constant (O5 in its local form, or GR).

Under (1), E2 shows that any remaining universal variation of scale is absorbed into the metric as far as matter can tell; gravity then carries one extra scalar, which must be as weak as the tests of GR require. Under (2), E4 shows that the field equations coincide. Every test of GR so far is therefore also a test that the theory of objectivity passes, provided the bounds of N2 and N5 hold and any universal scale field is within E8b.

## 3. Departures: where the two theories differ

| Difference | What objectivity says | What GR says | How to tell them apart |
|---------|-----------------------------------------------|---------------|-----------------------------|
| Composition-dependent variation of scale | possible; it is the theory's only observable new content (O6). With a linear coupling a free field cannot carry it across cosmic time above about 2 to 3 × 10⁻⁶ (N7) and a decaying one can, within a window of lifetimes (N9); a quadratically coupled free field may carry more (N12). *Noted (2026-12-25): the window of N9 follows from drift and decay alone; for a shift of 10⁻² free fall toward the Sun excludes the coupling it needs, unless an unspecified hidden sector screens the field (note at N4 in [theory.md](#ch-theory)).* | excluded (Einstein equivalence principle: universality of free fall and local position invariance) | free fall (η < 2.5 × 10⁻¹² per unit potential, N2), clock ratios (N5); next, the ²²⁹Th nuclear clock, expected to be much more sensitive to v/Λ_QCD than an atomic clock, by a factor not yet established (N6) |
| The value of Λ | fixed by the history in the global form | free | a measured Ω_K > 0 (open space) or a dark energy still constant at the turnaround ends the global form (H5, H8) |
| The fate of the universe | finite: a crunch, in the global form | any | the same tests |
| The meaning of time at T = 0 | a massless particle has no proper time; a plasma keeps a trace by the running (A3); O2 says nothing about a part with T = 0 | proper time is defined for massive observers only; same conclusion for null curves | none: the readings agree |

## 4. Edges: where the correspondence stops

These are the places where one might expect the correspondence to break. Some turn out to be settled: conformal matter, bound clocks (classical, stationary) and the Hawking lifetime are proved. At the others the correspondence does not fail; it **stops**, because neither theory as stated says what happens. Each row says which case it is, and what would be needed.

| Region | What happens to the correspondence | Standing |
|---------|------------------------------------------------------------|--------------------------------|
| **Singularities** (bang, crunch, black-hole interiors) | T and ⟨T⟩ are integrated up to a cutoff. For matter stiffer than radiation near the singularity the integral grows like ln(1/a) (H7, H9). The sign of the residual Λ then depends on the cutoff (H10). By change 5, a result that moves with a regulator is not objective, so H10's value is a demand on physics beyond the cutoff, not a prediction. What survives every cutoff is a bound (H11): the residual rises with ln(cutoff) but stays below the largest Λ at which the history still recollapses. Checked for three potentials (quadratic, quartic and exponential). The bang end is generically kinetic, even with most of the turnaround density in the potential, so assuming that the history begins with inflation does not remove the bang's logarithm (H13). In one physical model of the end, an effective bounce at density ρ_c, the cutoff is no longer a choice: the bounce acts exactly as a cutoff at 4ρ_c (H12). A repeating bounce, however, conflicts with the global form's finite 4-volume. GR itself is incomplete there (singularity theorems). | **open**: the theory is silent until the singular ends are described by physics |
| **The Planck regime** (ρ ≳ ρ_Pl) | Both the metric description and the unit M_Pl lose their meaning. O4 (λ and β_λ close to zero at M_Pl) is a postulate about this boundary, not a description of it. | **postulate** (O4), otherwise open |
| **Conformal matter** (radiation, massless fields, a theory at a fixed point) | T = 0 classically, so this matter adds nothing to the trace. For massless particles GR agrees: null curves have no proper time (P3). O2 does not decide what can be counted inside such matter. With interactions the anomaly restores T ∝ β (A3). | **proved** (classical, one loop) |
| **Quantum states of fields** | P1 is proved for classical point matter only. Whether ⟨T⟩ in a quantum state counts ticks is not shown. For an energy eigenstate of a closed system, the stationarity argument of E6 applied to expectation values gives ⟨∫T^ij⟩ = 0 and so ⟨∫(−T)⟩ = E. This is the basis of the trace-anomaly decomposition of the proton mass, which connects to A1 and A2 (imported, not proved here; normalisation of momentum eigenstates needs care). The equivalence of frames that E2 relies on may also fail at the quantum level (Faraoni and Nadeau 2007). | **open** |
| **Bound clocks** (atoms, nuclei) | For a stationary, closed system the stresses integrate to zero (von Laue 1911), so ∫(−T)d³x = Mc² with M the total mass, binding energy included (E6). So the clock's accumulated scale breaking is Mτ: a bound clock reads its whole mass, not the sum of its parts' rest masses. | **proved** classically for stationary systems (E6; the theorem is known), and for non-relativistic hydrogen in any energy eigenstate (E6b, the quantum virial theorem). Relativistically too: the Dirac electron's ticks equal its energy to all orders in Zα (E6d). The condition is isolation: light in a periodic box is stationary but reads no mass (E6c, consistent with P3). Self-gravity is a second condition: the trace integral of a star is Mc² − 6∫PN dV (E10). Relativistic quantum bound states and non-stationary systems: **open** |
| **Infinite universes** | The 4-volume average is not defined. The global form excludes them (matter scales vanish, D'Amico et al. 2017); the local form allows them, with ΔΛ free. | **proved** as a dichotomy (C5); the theory takes the local form, which allows them; whether the world is like that is not shown |
| **Horizons** | The causal class is the same in both theories; nothing in the five changes alters it. The Hawking lifetime corresponds to a pure number: a hole lives 3840π (M₀/m_Pl)⁴ of its own Compton ticks (E5), about 8 × 10¹⁵⁵ for a solar mass. Its radiation is massless and adds nothing to the trace (P3). The interior singularity is the edge of the row above. | **proved** given the imported evaporation law; the (M₀/m_Pl)⁴ scaling holds for any constant emission coefficient (E5b), only the prefactor depends on the species. With the imported Bekenstein–Hawking entropy, the lifetime in ticks is S²/(64π²g), i.e. 240 S²/π for E5's law (E5c). The entropy needs no translation (a pure number); its microscopic origin is **open**; the interior is **open** |

![The singular ends (H10, H11). For three potentials the self-consistent residual Λ changes sign as the cutoff rises, so its value is not objective; it never passes the edge beyond which the history no longer recollapses, and that bound is. The steep rise of the exponential case between 10¹⁴⁰ and 10¹⁷⁰ is in the data, not an artefact of the grid.](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/singular-ends.svg)

## 5. Coherence check

Every row of section 1 is consistent with every other, by these checks:

- E1, E1b, E1c and F1: a single scale is a change of units. Its invariants are dimensionless, both locally (F1) and globally (E1 to E1c).
- E2 and S3: the free-fall law of S3 reduces to geodesic motion exactly when f_A = f_B. This is the same condition under which S4's rate matrix has rank one: one common time.
- E3, P1 and P3: proper time, Compton phase and the trace are one quantity in three units, and all three vanish on null curves.
- E4, C1 and C5: GR's free Λ, the local form and the global form are one equation with ΔΛ free, ΔΛ free, and ΔΛ = 0.
- E6, P1 and A1, A2: a bound clock reads its total mass (E6). For a hadron that mass is almost all the anomaly term (A1), and the two-origin split of S2 is the split of that total (A2). So the clock that O6 compares between kinds of matter is the same quantity that E6 integrates and that A1 and A2 decompose.
- E5 and E1: the Hawking lifetime in ticks is a ratio of masses to the fourth power, so it is invariant under E1's change of units, as every objective statement must be. E5b and E5c keep this: the emission coefficient g and the entropy S are pure numbers, so Φ = S²/(64π²g) is invariant too.
- H11, B7 and change 5: the bound of H11 is what remains when the regulator is varied over all values. That is the test change 5 puts on every statement, applied to the theory's own result. The bound is in units of the turnaround curvature, a ratio, so it is also invariant under E1.
- C6 and change 4: cutting a history into cells is a labelling of the history. C6 shows that the 4-volume average, and so Λ in the global form, does not depend on it. Other averaging rules do, so change 4 selects this rule.

A contradiction between rows would be a defect of the theory; none is known. The review of the repository as a whole is [review.md](#ch-review).

## 6. What each reader sees (2026-12-16)

The static metric is ds² = N²(−c²dt² + h): a rate field N times an optical geometry h. Each reader sees one part and misses another. The misses are stated counterexamples or bounds. The same table, with SIRA's numerical results, is in SIRA `research/notes/A94-readers.md`.

| Reader | Reads | Does not see | Row |
|--------------------|---------------------------------------------------|--------------------------|---------|
| a clock at rest | N | h | E9 |
| the ordered readings of P and ε inside matter | ln N(b)/N(a) = ∫(−dP)/(ε + P), with no G or radius; SIRA's certified intervals on published tables give the Earth's centre 2.4 to 2.5 years younger than its surface (PREM; as Uggerhøj et al. 2016), the Sun's about 39,000 years (Model S; their Eq. 15 gives 3.9 × 10⁴), and a 1.4 M☉ SLy neutron star's interior ln N = 0.242, where the Newtonian route is 37 % low. On Sirius B the vacuum part is measured by light, a redshift of 80.65 km/s (Joyce et al. 2018); a cold white dwarf of its mass reads an interior part 1.76 times larger from its matter (E9b; 1.77 in general relativity), and the same model gives the measured redshift to 0.6σ, while an iron composition misses it by 41σ | the vacuum part of a path (P = 0) | E9 |
| local P/ε at one place | w | the clock ratio to infinity (Middle Ground N-03) | E9 |
| the energy per particle μ in a cold star | N up to a constant: μN is constant | hot or mixed matter | E9b |
| a light ray, and the causal order | h | N, and a universal scale share f of the potential | E8, E8c |
| light bending, Shapiro delay | the curvature of h, 2(1 + γ)GM/(bc²), with γ = 1 − 2f | f except through γ; Cassini gives f ≤ 1.25 × 10⁻⁵ | E8, E8b |
| the photon sphere | a geodesic circle of h at 3M | the innermost stable orbit (6M), which needs N | E8d |
| an orbiting or falling body | N and h: its effective potential is N²(1 + L²/r²); the rest-mass part, N² alone, is what light lacks | — | E8d |
| the redshift across cosmic time | the ratio of the scale of matter at observation and at emission | expansion and growing masses separately | E11 |
| what gravitates | ∫(ε + 3P)N dV = Mc² (Tolman) | — | E10 |
| the trace integral | ∫(ε − 3P)N dV = Mc² − 6∫PN dV | radiation, which is traceless; it is not without energy or mass in a closed box | E10, E6c |

In the static case the middle ground between relativity and objectivity is this split. Time, N, can be carried by matter: inside matter the ordered tensor fixes it. Space keeps h, which fixes the causal order without any clock, which matter curves, and which light measures.

One dimensionless number compares the two readers on the same body. It is the interior part of the clock ratio, read from matter, divided by the exterior part, read by light or orbits: ln(N_surface/N_centre) / ln(N_∞/N_surface). Being a ratio of two clock ratios, it does not depend on units or description.

| Body | Interior/exterior | Note |
|-------------------------------------------------------|------------------------|----------------------|
| uniform Newtonian sphere | 0.5 | |
| Earth (PREM) | 0.79 | |
| 1.4 M☉ SLy neutron star | 1.11 | |
| Sirius B | 1.76 | against its measured redshift |
| Sun (Model S) | 4.02 | |

It measures how far the mass is concentrated toward the centre. SIRA computes it in `research/notes/A94-readers.md`.


# The space of theories: Newton, Einstein, quantum theory and objectivity {#ch-theory-space}

The correspondence (chapter 3) puts objectivity next to general relativity. This chapter places both in the whole space of theories, together with the sibling projects, and says what the map leaves out.

## 1. The known map: the cGh cube

Physical theories can be placed by which universal constants they keep finite: 1/c (relativity), G (gravity) and ħ (quantum theory). This gives a cube. Its eight corners are Newtonian mechanics, special relativity, Newtonian gravity, general relativity, quantum mechanics, quantum field theory, Newtonian gravity with quantum mechanics, and quantum gravity. Each edge is a limit, for example special relativity → Newton as 1/c → 0. The scheme goes back to Bronstein. Zelmanov (1967) made it a cube, and Okun reproduced it (1991) and discussed a hypercube with Boltzmann's k as a fourth axis (2002). A 2024 paper proposes Milgrom's acceleration a₀ as a new constant. One known objection: Newtonian gravity is not a plain c → ∞ limit of Einstein's theory; the careful limit is the Newton–Cartan theory.

*Search, described:* two web searches on 2026-12-08 ("cGh cube Bronstein Zelmanov Okun"; "cube of theories extended fourth axis varying constants"). Neither found an axis for varying ratios of scales. This is not a claim that none exists.

## 2. Objectivity is an axis, not a corner

Every corner of the cube keeps every ratio of scales constant. Objectivity lets the ratio v/Λ_QCD vary (O6). It is a fourth axis, ε, and the hypercube (1/c, G, ħ, ε) has sixteen corners:

![The space of theories. The cGh cube (left) is ε = 0. Objectivity's axis ε gives a second cube (right). Corners are coloured by standing. The ladder Newton → special relativity → general relativity → objectivity is one path through the space. The desert, the edge from quantum field theory to quantum gravity, is where SEED and DESSERT work.](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/theory-space.svg)

How the new axis depends on the others is not fixed by the picture. It depends on what makes the ratio vary, so three models were computed (proofs [`theory_space.py`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/theory_space.py), L3 and L4):

| Model | What sources the variation | Are the limits consistent? | Consequence |
|---------|---------------------------------------|-------------------------|---------------------------------|
| A | an independent field with ε per unit length | **no**: 1/c → 0 gives an infinite force | rejected (L3) |
| A′ | the same with ε per unit c⁻² | yes | ε is a full fourth axis; all sixteen corners are distinct |
| B | matter, through gravity (the form in which N2 bounds O6) | yes, every order of the limits | the corners without gravity fold onto ε = 0 (L4) |

![Left: whether the two orders of the limits agree on each face of the classical cube (1/c, G, ε), in each model. Right: what each corner sees in Model B. In the Newtonian corner of objectivity, clocks of different matter agree but the matter falls differently.](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/theory-space-limits.svg)

**Model B follows from a coupling to the trace, with one condition (L8).** A light scalar coupled to the trace T of matter, which the principle singles out (T1 to T5), gives a field proportional to 1/r, hence to U, with the factor c⁻² that U carries. That shape is forced. The strength is not: it is d = 2M_Pl²/M_\*², where M_\* is the scale of the coupling. If M_\* is tied to the Planck mass, d is a pure number and the effect vanishes with G, so the corners without gravity fold. If M_\* is an independent scale, the field survives G → 0 as a fifth force of its own strength, and the corners do not fold. So "objectivity needs gravity" is a statement about where M_\* comes from, not about the principle. The free-fall bound sharpens this (L15): d < 2.5·10⁻¹² needs M_\* > 9·10⁵ M_Pl, so the tie to the Planck mass holds only with an unexplained factor of a million, or with small charges. *Expected before computing:* a coupling of order one is allowed. It is not.

**Model B is the form this theory uses.** The O6 bounds are stated per unit potential U = GM/rc² (N2, after Damour and Donoghue). In it, objectivity depends on every other axis. It needs G, or it vanishes (L4). It carries the factor c⁻², or its limits fail (L3). It counts time in units of ħ (L5), and it is defined at the bottom of a flow whose top needs ħ and G (L6).

## 3. The gap in every model: the corners are points, a quantum corner is a flow

Each model above treats a corner as one theory. A quantum corner is not one theory. Its couplings run with the renormalisation scale μ, change 5 of the principle, so it is a line of theories. The edge from quantum field theory to quantum gravity is that line, from the electroweak scale to M_Pl = √(ħc/G). It is 16.7 decades long, and it is the desert. Its length diverges as G → 0 and collapses as ħ → 0, so the foundation O4 (λ and β_λ close to zero at M_Pl) can stand only where ħ, G and 1/c are all non-zero: on the edge into the quantum-gravity corner (L6).

![Inside the quantum corners: the Higgs self-coupling λ(μ) along the desert, with SEED's three-loop Standard Model flow. At the measured top mass λ(M_Pl) = −0.0103 (D3). The foundation λ(M_Pl) = 0 needs m_t = 170.97 GeV in the Standard Model alone, or a contribution from the desert: the dashed line is a boson with a vacuum value at 10⁹ GeV whose jump meets F1 but leaves β_λ(M_Pl) ≠ 0 (L7); DESSERT's budget for an empty desert is |D| < 0.0019. Objectivity's ratio v/Λ_QCD sits at the bottom of the same axis.](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/theory-space-flow.svg)

**What can fill the edge (L7, from DESSERT).** The meter reads: if λ vanishes at M_Pl (F1), the desert must add about +0.011 to λ. Only bosons can add; fermions such as heavy neutrinos subtract (DESSERT P3).

| Resident on the edge | Mass range on the μ axis | F1 (λ = 0 at M_Pl) | F2 (β_λ = 0 at M_Pl) | Source |
|-----------------------------|----------------------|----------------|----------------|------------------|
| Z2-odd scalar, no vacuum value (dark matter through the Higgs portal) | about 700 GeV for the thermal relic | would be met | — | **excluded**: direct detection would see it 19 to 25 times too strongly (P4, P9) |
| singlet with a vacuum value | any, 1 TeV to M_Pl | met with λ_hS ≈ 0.055 to 0.067 | missed: +6.96·10⁻⁵, the same at every mass | P3, P9 |
| SMASH threshold (axion, Peccei–Quinn field, heavy neutrinos) | 10⁸ GeV to Λ_I = 4·10¹⁰ GeV | met with a jump δ = 0.0112 to 0.0116 | missed: +7.0·10⁻⁵, the same at every mass | P10; reproduced here (L7) |
| heavy neutrinos alone | above about 5·10¹³ GeV they exceed the budget | made worse | — | P3 |

β_λ(M_Pl) drops from +16.7·10⁻⁵ in the Standard Model to about +7·10⁻⁵, which is 7 σ_β from zero. The drop comes from λ(M_Pl) going to 0, not from the resident: no mass and no position on the μ axis changes it. So on this edge the foundation O4 splits. F1 can be met anywhere along a wide stretch of μ; F2 is met by none of the residents studied, and therefore fixes no mass and does not fix the axion's. The data do not choose between a singlet with a vacuum value and SMASH; only a measurement can. Not decided by these studies: whether SMASH is right, other values of λ_s than 0.1, a first-order phase transition, residents outside the table, and whether F2 must be required at all.

**Two residents together (L10, L11).** A single resident cannot meet F2: for the singlet with a vacuum value, β_λ(M_Pl) at the F1 point is +7.1·10⁻⁵ at λ_s = 0.01 and rises to +8.7·10⁻⁵ at 0.1 (+1.9·10⁻⁴ at 0.3), so no self-coupling helps (L10; expected, because the portal term moves β_λ the wrong way). Two residents can: the singlet with a vacuum value raises λ and one seesaw neutrino lowers it, and the two conditions are then met at y_N = 0.27 ± 0.01, nearly independent of the singlet's mass (L11). The seesaw turns y_N into a neutrino mass, M_N = 4.5·10¹³ GeV for a heaviest light neutrino of 0.05 eV, and 2.3·10¹⁴ GeV for 0.01 eV. *Expected before computing:* F1 and F2 met, but with nothing predicted (two conditions, two couplings, as in D4). *Result:* a number appears, y_N ≈ 0.27, because the seesaw ties the neutrino coupling to its mass; but it is conditional on one neutrino, a singlet with λ_s of order 0.1, and SEED's three-loop flow with one-loop thresholds, and M_N moves with the unknown absolute neutrino mass. It is a place to look, not a prediction. *Added 2026-12-09 (a coordination note of the lab, clickbytes `physics/ALIGNMENT.md`; the comparison is exploratory, in `physics/JUNCTION.md`):* the result is also conditional on F2 being imposed at the end point M_Pl. Moving the end point among M_Pl, M_Pl/√2 and M_Pl/√(8π) changes β_λ there by a factor of about 1.9, so y_N and with it M_N move too; F1 alone moves the critical top mass by only 0.03 GeV, and tangency (min λ = 0) does not depend on the end scale. The phrase that follows from this and from review R28 is: *F2 is met by none of the single residents, and with two residents it fixes a mass only if F2 is imposed at the end point of the scale.*

**L11 under tangency (2026-12-09) [computed].** The same pair (singlet with a vacuum value, λ_s = 0.1, M_S = 10⁹ and 10³ GeV; one seesaw neutrino, m_ν = 0.05 eV; m_t = 172.60 GeV), run with SEED's three-loop flow and one-loop thresholds (step functions) through `archive/handover/seed_lambda/seed_lambda.py`, unchanged; script and output in `analysis/l11-tangency/`. Gate: F1 and F2 at M_Pl give y_N = 0.2729, M_N = 4.52·10¹³ GeV, as in L11. *Expected before computing* (`analysis/l11-tangency/PLAN.md`): under tangency no y_N is fixed. *Result:* tangency (TAN, min over M_t ≤ μ ≤ μ_end of λ = 0) is one condition on two couplings, so it leaves a family: for every y_N from 0 to the L11 value one κ makes λ touch zero (κ = 0.0669 to 0.0694 at M_S = 10⁹ GeV), and **no y_N is selected**. The touching point is strictly inside the range and rises with y_N: μ* = 1.6·10¹⁸ GeV at y_N = 0, 3.2·10¹⁸ at 0.20, 1.1·10¹⁹ at 0.27; there β_λ = 0 up to the grid's resolution (|β_λ| ≲ 10⁻⁶). At y_N = 0.273 the touching point reaches M_Pl, which is exactly the F1 + F2 point: L11's y_N is the edge of the interior-tangency family, not a value inside it. Above it the minimum sits at the end point with β_λ < 0, and the end scale enters again. This edge depends on the end scale: F1 + F2 at M_Pl/√2 (8.63·10¹⁸ GeV) gives y_N = 0.260 (M_N = 4.1·10¹³ GeV), and at the reduced Planck mass (2.43·10¹⁸ GeV) y_N = 0.171 (M_N = 1.8·10¹³ GeV), a factor 2.6 in M_N; with M_S = 10³ GeV the values are 0.275, 0.262, 0.176. The interior part of the family does not depend on the end scale (the same κ and μ* wherever μ* < μ_end). So under the objective form two residents fix no neutrino mass; they only bound y_N from above by the end scale (y_N ≤ 0.27 for μ* ≤ M_Pl, i.e. M_N ≤ 4.5·10¹³ GeV at 0.05 eV), a bound that inherits the convention. Conditional on one neutrino, the singlet's λ_s = 0.1, step thresholds and one-loop new physics.

So the complete map has a fifth coordinate, μ, which lives only inside the quantum corners. The two ends of the theory meet on it: O6 at the bottom (v against Λ_QCD) and O4 at the top (λ at M_Pl).

## 3b. The shape that results

Putting L4, L6 and L7 together gives the shape of the space in the form this theory uses: the cube, with objectivity's layer only on the face with gravity, and the desert edge drawn as its scale.

![The shape of the space of theories after L4, L6 and L7: the cGh cube with objectivity's layer built only on the face with gravity (twelve corners, not sixteen), the ladder Newton → SR → GR → objectivity, the edge from quantum field theory to quantum gravity drawn as the desert in the scale μ with what can fill it, and the region with both ħ and G where every open question lies](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/theory-space-shape.svg)

## 4. Where the sibling projects sit

| Project | Where on the map | What it supplies |
|----------------------------|------------------------|------------------------------------------------|
| [time-matters](https://github.com/clickbytes/time-matters) | the objectivity corner and its clocks | changes 2 to 4: units, the reference clock, the labelling of a history |
| [SEED](https://github.com/clickbytes/seed) | the μ coordinate inside the quantum corners; the edges as limits | the three-loop flow; its finding F006, that exact limits link laws (the Newton limit of special relativity among them), is the cube's edges measured in a corpus |
| [DESSERT](https://github.com/clickbytes/dessert) | the desert edge, QFT → quantum gravity | the meter D for what the desert contains, the budget B = 0.0019, twelve closed studies |
| [mass-confusion](https://github.com/clickbytes/mass-confusion) | the ε cube | paradoxes read as differences of scale between kinds of matter (O6) |
| [quasars](https://github.com/clickbytes/quasars) | the edge general relativity → quantum gravity, at horizons | the end of a black hole's life; here E5 to E5c |

## 4b. Time across the ladder, measured

In Model B the two kinds of test are not equal. Free fall (MICROSCOPE) bounds the variation per unit potential at 2.5·10⁻¹², the best clock comparison at 1.0·10⁻⁶: free fall is tighter by a factor 4·10⁵ (L9). At the Earth's surface that leaves a shift of ln(v/Λ) below 1.7·10⁻²¹, which a clock pair sees times (f_A − f_B) < 1. The ladder's own signals are far larger: 1.2·10⁻¹² for special relativity at the equator and 7·10⁻¹⁰ for general relativity.

![Time across the ladder, measured: the fractional rate difference of two clocks at the Earth's surface. Newton gives none, special relativity 1.2·10⁻¹² at the equator, general relativity 7·10⁻¹⁰. For objectivity in Model B the bound from free fall leaves at most 1.7·10⁻²¹, three orders under the best clocks.](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/theory-space-time.svg)

The result holds for a field sourced by gravity. A free field (Model A′) is not bounded this way, and there clocks can win. *Expected before computing:* free fall wins by about three orders. It wins by five and a half, so the expectation was too small.

## 4c. The Newtonian corner, in detail

The c → ∞ limit of a particle whose mass follows the potential gives the Lagrangian ½m₀v² + (1 − s)m₀U (L12): each species falls with its own gravitational coupling, and clocks of different matter agree. Standard Newton–Cartan theory has one connection for all matter and is the case s = 0, that is, the correspondence limit E7. For s ≠ 0 the limit is Newton–Cartan with a connection per species: the equivalence principle is broken at order c⁰.

The quantum Newtonian corner (ħ, G, ε, without c) is probed by atom interferometers. They are not competitive in this theory (L13): the best 85Rb/87Rb result bounds the variation per unit potential at 2.0·10⁻⁶, 8·10⁵ times weaker than MICROSCOPE, because two isotopes differ in Higgs-made fraction by only 4.6·10⁻⁶. *Expected before computing:* about 10³ weaker. The expectation ignored how small the isotope difference is. A useful test there would need two different elements. Only the abstract of the interferometer paper was read.

## 5. Carrying time across the map

A tick count N = mc²τ/ħ diverges as c → ∞ or ħ → 0, but N times the Compton time ħ/(mc²) stays τ in every corner (L5). So time can be carried across the whole map, as count times Compton time, with two exceptions. Light carries none: for m = 0 the product is 0 × ∞ (P3). And two kinds of matter disagree if ε ≠ 0 (S2, L4).

## 6. What the map does not know

- **Unknown corners.** Quantum gravity, and quantum objectivity with it, is unknown to everyone. Quantum Newtonian objectivity is open: it has not been worked out.
- **More axes.** The map is a projection. Boltzmann's k has been proposed as an axis (Okun), and so has Milgrom's a₀ (2024). The coordinate μ is needed inside the quantum corners (L6). There may be more. A fifth level of the ladder would relax the causal class itself, as in quantum superpositions of causal order. If it exists, it lies in the unknown corner.
- **Model choice.** Model B is the form the bounds use. A variation with a source of its own (Model A′) would unfold the corners without gravity into theories of their own.

## 6b. The hypotheses as a graph

![The hypotheses of the theory as a graph: the selection rule, O1 to O3 and O6 (proved in the models stated), the postulates O4 and O5, and the tests that bound or would refute them. O4 hangs on a separate branch: it does not follow from the rule.](https://raw.githubusercontent.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/figures/hypothesis-map.svg)

One root, the selection rule. Three results follow from it in the models stated and meet in O6, the testable core for local physics, which free fall bounds four hundred thousand times harder than clocks (L9). O5 is a postulate; its optional form ΔΛ = 0 has its own refuter in cosmology. O4 is a postulate on a separate branch: nothing in the rule implies it, and on the desert edge it splits: F1 can be met by one resident, F2 by none of the single residents studied, and both by two residents together (L7, L10, L11).

## 6c. A fifth level: indefinite causal order (literature, 2026-12-08)

The selection rule keeps one structure absolute: the causal class. A level that drops it is discussed in quantum information and quantum gravity as **indefinite causal order**. *Search, described:* one web search on 2026-12-08 ("indefinite causal order quantum gravity quantum switch Oreshkov Costa Brukner causal structure superposition review"); only search snippets were read, not full texts. What the snippets give:

- The process-matrix framework of Oreshkov, Costa and Brukner (2012) describes quantum operations without a background causal order, and shows that a global causal order is not needed for quantum theory to hold locally.
- Hardy's programme takes a theory of quantum gravity to have a causal structure that is both dynamic, as in general relativity, and indefinite, as in quantum theory.
- The quantum switch, in which a control system sets the order of two operations, has been realised in optical experiments (a causal witness 18 standard deviations beyond the definite-order bound, Goswami et al.). Whether such optical switches are genuine indefinite causal order is debated; the gravitational version, a source in a superposition of two places, is the one that would be.
- Reviews to read before citing: Brukner, "Quantum causality" (Nature Physics 2014); the experimental reviews arXiv:2009.00515 and arXiv:2405.00767.

**What this says for the thesis.** A fifth level exists as a research field, so the ladder is not closed above objectivity. It would relax the one structure this theory keeps. It lies in the corner with both ħ and G, where the map already has no theory (quantum gravity, quantum objectivity). Nothing here derives it from objectivity or excludes it. The standing of the leaf is "named, with literature, not worked".

## 6d. The axioms, and which depend on which (I1, 2026-12-08)

One list, from the postulate table of chapter 2. "Needs" means: the proposition is proved or stated only with that item in place, as the documents have it. This is a reading of the documents, not a new independence proof.

| Item | Needs | Independent of the rest? |
|-----------------------|-----------------------|-------------------------------------------------------|
| Selection rule (no absolute structure except the causal class) | nothing | the root; E7 shows GR is its frozen sector |
| O1 two invariant structures | the rule | follows from T1 to T3 plus an import from time-matters (D3-001, D3-003) |
| O2 time is broken scale | O1, flat space, isolated classical bodies of bounded size | a theorem there (finite-time E6); particle by particle P1 to P3 |
| O3 two origins of mass | the Standard Model's scales | proved in a one-scale model (A1, A2) |
| O6 observability | E6, O3 | proved in the two-origin model (S1 to S4); its size needs a source for the variation (Model B, L8) and a scale M* (L15) |
| O5 closure Λ = κ⟨T⟩/4 + ΔΛ (ΔΛ = 0 optional) | P1, P2 (not O2: the universe is not an isolated body); global or local sequestering (C1, C5) | **independent**: the rule does not decide it (C5); the global form is refutable (H8) |
| O4 Higgs foundation F1, F2 | nothing in the rule | **independent**: F2 does not follow from the trace (L14); F1 needs a boson on the desert edge (L7) |

Two choices are not axioms but must be stated with the theory: the sourcing of the variation (Model B, with the scale M* of L8 and its price in L15) and the form of O5. The test suite checks that every proposition quoted in the README has a proof; it does not check this table, which a reader should re-derive from chapter 2 before relying on it.

## 7. Conclusions

| # | Conclusion | Standing |
|---------|-------------------------------------------------------------------------------------|---------------|
| 1 | Objectivity is not a new corner but a new axis. In the form its bounds take (Model B), that axis exists only where gravity does, and it depends on every other constant: G (L4), c (L3), ħ (L5, L6). That it needs gravity holds if the coupling scale is tied to the Planck mass; otherwise the corners do not fold (L8). | proved in the models stated; the tie is an assumption |
| 2 | Its Newtonian corner has absolute time but composition-dependent free fall. Free-fall tests (MICROSCOPE) probe that corner; clock comparisons probe the relativistic one. In Model B free fall is the sharper test by 4·10⁵ (L9). | proved (L4); numerical (L9) |
| 3 | Every gap of the theory lies in one region: the corners where ħ and G are both non-zero, and the desert edge that leads there. | follows from L6 and chapter 3, section 4 |
| 4 | The cube misses a coordinate, the scale μ. SEED and DESSERT work on exactly that coordinate, and O4 is a condition at its top end. | proved (L6); O4 itself is a postulate |
| 5 | Time can be carried across the whole map as ticks times the Compton time, except for light and between kinds of matter when ε ≠ 0. | proved (L5, P3, S2) |
| 6 | On the coordinate μ the foundation O4 splits: F1 can be met by a boson almost anywhere along μ (a singlet with a vacuum value, or SMASH between 10⁸ and 4·10¹⁰ GeV); F2 is met by none of the single residents studied and fixes no mass (for any λ_s, L10). Two together, a singlet with a vacuum value and one seesaw neutrino, meet both, with y_N = 0.27 ± 0.01 (L11). | numerical (L7, L10, L11, DESSERT P3, P9, P10) |


# Decision: the form of O5 {#ch-decision-o5}

**Status: the theory takes the local form as its base and keeps the global form as a named optional hypothesis. The comparison below is kept as its record; its recommendation was not followed.** (review.md R12; plan.md step 1.)

O5 in its global form says that the vacuum curvature is fixed by the history of matter. Vacuum-energy sequestering comes in two forms, which are one equation with one constant (C5, from Kaloper, Padilla, Stefanyszyn and Zahariade 2016, eqs. 9 and 10):

  Λ = κ⟨T⟩/4 + ΔΛ.

| | **Global form: ΔΛ = 0** | **Local form: ΔΛ free** |
|------------|---------------------------------------------------|--------------------------------------|
| What it is | Kaloper and Padilla 2014. Two global constraints; the 4-volume must be finite. | KPSZ 2016. The same cancellation of vacuum energy, from local 4-forms; ΔΛ is a ratio of fluxes, "to be fitted to observations". |
| Relation to GR | GR plus one global equation (E4) | exactly GR with a free Λ, plus the cancellation of the vacuum energy of matter loops (E4) |
| The universe | must be closed (H5, H6) and must recollapse | any curvature; may expand for ever |
| Today's acceleration | almost all of it must be a transient that decays before the turnaround (H8: the constant part is below 0.42 % of the observed Λ) | may be ΔΛ itself |
| The sign of the constant part | fixed by the history: negative for fluids with p ≤ ρ/3 (C3, Avelino 2014); positive with a light scalar and a high cutoff (H10) | free |
| What the principle can say at the singular ends | a cutoff-independent bound (H11), with a physical cutoff in one model (H12) | nothing is needed: ΔΛ absorbs it |
| Refuted by | a measured Ω_K > 0 beyond errors (open space, k < 0; Ω_K = −k/(aH)², so closed space has Ω_K < 0); a dark energy that stays constant (w = −1) for good; a universe that does not recollapse (the last two cannot be shown by any finite record) | nothing cosmological; the two-origin model behind O6 can fail if several clock drifts or free-fall differences do not fit one d ln(v/Λ_QCD) (theory.md, "What would count against the two-origin model") |
| Status of O5 | a prediction | a cancellation without a prediction |
| Results that count as predictions | H1 to H12, C3, C4, C6, and everything in the other column | E1 to E7, O6 with N2 to N11, the cancellation C1 |

## What each choice commits the theory to

- **Global.** The theory makes two cosmological bets beyond GR: space is closed, and the present acceleration ends. Only the first is open to measurement now (Ω_K); today's w(z) does not test the second, since the closure allows the change to come later. A robust detection of Ω_K > 0 (open space) would end the theory in this form; a flat universe can only be approached, never confirmed, so the test is one-sided. Planck 2018 with BAO allowed it (Ω_K = 0.0007 ± 0.0019). DESI DR2 with the CMB and w = −1 leans the other way, 2.1σ toward open space; with the dark energy left free that pull is gone (see *The data since*, below).
- **Local.** The theory keeps every result that does not need ΔΛ = 0: the whole correspondence with Einstein (E1 to E7), duration as accumulated scale breaking (P1 to P3), the trace anomaly (A1 to A3), and its one observable, O6 (N2 to N11). It gives up the claim to explain the value of Λ.

## The data since (checked 2026-12-08)

DESI DR2 BAO (arXiv:2503.14738 v3, Phys. Rev. D 112, 083515; Table 5 and Table 6 read in the full text):

| Quantity | Value | What it does to the global form |
|---------|----------------|---------------------------------------------------------------------------|
| Ω_K, DESI + CMB, ΛCDM + Ω_K | (2.3 ± 1.1) × 10⁻³ | the closed region (Ω_K < 0) lies 2.1σ out; DESI itself says it finds no significant preference for non-flat. Not yet "beyond errors", but the first measurement on the wrong side of the bet. H8 at 3σ (Ω_K ≥ −1.0 × 10⁻³) tightens from 0.42 % to about 0.14 % of the observed Λ (u*(−Ω_K)/Ω_Λ, Ω_Λ ≈ 0.70) |
| w₀, w_a, DESI + CMB + SNe | w₀ = −0.84 to −0.67, w_a = −0.62 to −1.09; 2.8σ to 4.2σ over ΛCDM, by SN sample | w₀ > −1 today: dark energy weakening, the direction the global form needs (a transient). It does not show that it decays to zero before the turnaround |

Caveats, not yet resolved here:

- ~~The Ω_K figure assumes w = −1, which the global form denies.~~ Read on 2026-12-08, same paper, Table 5, w₀w_aCDM + Ω_K block: 10³Ω_K = 1.1 ± 1.3 (DESI + CMB + Pantheon+), 0.6 ± 1.3 (Union3), 0.8 ± 1.3 (DESY5); DESI alone −2 ± 56. All within 1σ of flat and on the open side. H8 at 3σ then bounds the constant part of Λ below 0.38 to 0.45 % of the observed value, back at the earlier 0.42 %. The paper states that freeing Ω_K does not move w₀ and w_a toward ΛCDM. `proofs/discharge.py::p0_gate_dynamical`.
- CMB alone (Planck PR4 likelihoods) pulls the other way, 10³ Ω_K = −8.7 (+6.2/−5.6) [search summary, not read].
- DESI DR2 Results IV (arXiv:2607.27410, abstract only) gives 2.7σ (DESI + CMB) and 3.2σ (with SNe) for w₀w_a; its Ω_K was not read.

So, corrected: **the curvature pull against the global form exists only if the dark energy is a constant.** With the dark energy free, as the global form requires, closed space is not disfavoured and the w(z) data are compatible with the transient but do not test it. DESI DR2 does not refute the global form. These numbers change neither column's proofs. The question of whether the transient can be a vacuum that steps down is worked in [discharge-plan.md](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/discharge-plan.md): a discharge changes the flux that ΔΛ is made of, so it belongs to the local form, and a late step fits the data half as well as CPL.

## What the electron literature and the crossing add (2026-12-16, SIRA K173, R178; written before the decision)

- **The crossing.** DESI's extended dark-energy paper (arXiv:2503.14743, text) says models without a crossing cannot yet be ruled out; flat thawing models trail w₀w_a by 7.8 to 14.9 in χ² (our subtraction of its Table 3), and reconstructions that assume no parametrisation also cross near z ≈ 0.5. The minimal global form (a negative constant plus fields with w ≥ −1, H13) cannot cross. So in flat space it costs 4 to 15 in χ² against CPL (3.6 to 8.5 for the late step-down fitted here).
- **What closes the gap in the literature.** (i) Curvature: Dinda and Maartens fit thawing quintessence in a curved background as well as w₀w_a; they call the models "open", and their Figure 5 (the realistic model oTQR) gives an initial curvature 10⁶Ω_Ki = 7.3 (+3.9/−3.4), positive, which converts (our arithmetic: initial redshift ≈ 1100 from their Ω_ri = 0.244, not stated in the text) to Ω_K0 ≈ +3.4·10⁻³ (+1.8/−1.6), open, about 2σ from flat. The global form allows only closed space (Ω_K < 0): this route is not available to it. DESI's own Ω_K for ΛCDM + Ω_K is on the open side (2.3 ± 1.1 · 10⁻³), and the H₀ world cup II gives Ω_K = 0.0015 ± 0.0016 for the electron-mass model. (ii) A varying electron mass: with Smith et al., thawing dark energy plus Δm_e/m_e ≈ 1 % trails CPL + m_e by about 1.5 to 3 in χ². N12 shows a quadratic coupling can carry such a shift without a hidden sector (window 7·10⁻³⁰ to 5·10⁻²⁹ eV for the free field, which has onset factor 3/2; the equivalence-principle bound is not yet shown to hold, SIRA V185 and M187). *Noted (2026-12-25): computed since; free fall is passed only for part of the unknown phases (row N12 of [theory.md](#ch-theory), third note).*
- **What this does to the choice.** These data did not decide it. For the optional global form, the test now has three parts that can be fitted together (thawing dark energy with a negative constant, closed space, Δm_e at recombination; SIRA M181, not yet run). If any of the fits needs open space or a crossing, the minimal global form loses and the local form (C5) remains.

## Recommendation (Claude's, not the author's)

Adopt the **global form as the theory's main statement**, and keep the local form as the declared fallback. The reasons, in the order of the repository's rules:

1. Only the global form makes O5 refutable. The local form makes it an accounting identity.
2. Every proved result stays proved under either choice. The choice changes which results count as the theory's predictions, not which are true.
3. The fallback is not *ad hoc*: it is the same equation with one constant freed (C5). If the global bets fail, the theory loses its claim about Λ and keeps everything else.

Status: local form taken (see the top); results that depend on the global one stay marked.


# Bridges to established physics {#ch-bridges}

Before the theory derives anything of its own, each of its parts is tied to the established result it stands on. A bridge has four parts: the known framework, the known result re-derived here in our notation, the literature with an honest mark of how far it was read, and what the bridge shows about our own claim.

Marks: **[abstract]** the arXiv abstract page was read by an agent on 2026-12-07 (title, authors, journal, abstract; not the text). **[memory]** recalled, not read: a pointer to what must be read, never a support. Propositions B1 to B7 are in [`proofs/bridges.py`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/bridges.py); S, T and D in the other files of `proofs/`.

## 1. The five changes of description

| # | Change | Group of changes | Its invariants | Established result (re-derived here) | Literature |
|---------|---------|-------------|--------------|-----------------------------|----------------------------------------|
| 1 | coordinates | diffeomorphisms; locally, Lorentz transformations | the interval; scalars built from tensors | a boost preserves the Minkowski form (**B1**) | general relativity, textbook **[memory]** |
| 2 | units | positive rescalings of the base units; for fields, Weyl rescalings g → Ω²g | dimensionless combinations; for massless fields, the conformal class | Buckingham's π theorem: ħ, c, G, m_e, m_p, e² leave exactly three invariants, α, β = m_e/m_p, α_G (**B2**); a massless conformally coupled field does not register the expansion, a mass term does (**B3**) | Duff 2002, arXiv:hep-th/0208093 **[abstract]**: the time variation of dimensional constants "has no operational meaning"; Duff, Okun and Veneziano 2002, arXiv:physics/0110060, JHEP 03 (2002) 023 **[abstract]**; conformal coupling: Birrell and Davies **[memory]**; time-matters D3-001, D3-015 |
| 3 | reference clock | reparametrisations of a worldline, λ → f(λ) | relations between clocks (ratios of elapsed proper times) | the particle action is homogeneous of degree one, so the parameter drops out and its Hamiltonian vanishes; a constraint p² + m² = 0 replaces it (**B4**) | constrained Hamiltonian systems, Dirac **[memory]**; a clock's proper time as a quantum observable: Zych, Costa, Pikovski and Brukner 2011, arXiv:1105.4531, Nat. Commun. 2, 505 **[abstract]**; time-matters D5 |
| 4 | labelling of a history | permutations of the labels of events | the order relation itself and everything computed from it | relabelling leaves the number of relations, the longest chain and the degree spectrum unchanged (**B5**) | causal sets: Rideout and Sorkin 2000, arXiv:gr-qc/9904062, Phys. Rev. D 61, 024002 **[abstract]**: growth dynamics derived from causality and "a discrete form of general covariance"; time-matters D1 |
| 5 | renormalisation scale | the renormalisation group, μ → μ′ with couplings flowing | physical amplitudes; renormalisation-group invariant scales | with μ dg/dμ = −b₀g³, the scale Λ = μ exp(−1/(2b₀g²)) is independent of μ (**B6**) | Callan–Symanzik equation, dimensional transmutation, textbook **[memory]**; SEED and DESSERT for the Standard Model flow |

## 2. What the bridges show

**(a) All five have the same shape.** In each row a group acts on descriptions, and the objective statements are the functions constant on its orbits. Stated this way the five are one kind of thing: a redundancy of description. This answers the first open point of the README in part: a common definition exists ("an admissible change is one that leaves every relation between records unchanged; objective is what is constant on its orbits").

**(b) That is not yet a principle with content.** The same sentence holds for any gauge theory, and for general covariance it is a known objection (Kretschmann, 1917 **[memory]**; reviewed by Giulini 2007, arXiv:gr-qc/0603087 **[abstract]**, whose abstract speaks of the "difficulties" of defining general covariance and background independence): any theory can be rewritten so that it is invariant. Invariance has content only together with a statement of **which structures are fixed and which are dynamical**. For the theory of objectivity this is the real question, and it is where its own derivations must start: the claim is that *no scale is fixed* (the selection rule), not merely that scale can be relabelled.

**(c) Changes 2 and 5 are one change, not two.** Λ of row 5 has the dimension of a mass (**B6**), and a change of units leaves Λ/v alone only if the renormalisation scale is rescaled with the masses (**B7**). Units with a fixed regulator are not a change of description; they alter the one number, v/Λ, that **S2** shows to be observable. This is the conditional form of the extension of time-matters D3-015 to fields (gap L1), now a proved statement at one loop.

**(d) The theory's testable core is already in the literature, under another name.** **S2** and **S3** say that a field shifting v/Λ_QCD changes clock ratios and free fall together. Uzan 2011, arXiv:1009.5514 (Living Reviews in Relativity) **[abstract]** states the general fact: a varying constant implies an almost massless field coupled to matter and a violation of the universality of free fall. Damour and Donoghue 2010, arXiv:1007.2792 **[abstract]** give the couplings. So S2 and S3 are *known*; what the theory adds is the reading (among matter clocks and free fall, this is the only place where "time carried by matter" is observable) and the claim of completeness within the two-origin model.

**(e) Rows 3 and 4 are bridges by analogy only.** B4 and B5 are true, but nothing proved here links the vanishing Hamiltonian of row 3 or the order invariants of row 4 to the trace T. A statement that duration in general is accumulated scale breaking would link them. O2 is narrower (isolated bodies of bounded size) and does not.

## 3. Bridge 2: numbers for the core (done 2026-12-07)

Propositions N1 to N5, [`proofs/core_numbers.py`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/core_numbers.py). Ground: Damour and Donoghue 2010, arXiv:1007.2792, Phys. Rev. D 82, 084033, **read in full** (the arXiv PDF, text extracted on 2026-12-07; their equations 13, 64, 71 to 76, 86, 89, 90, 112 and Table 1 are used as printed).

- **N1, the mapping (proved).** The two-origin model of S2 is the dilaton framework with α held fixed (d_e = 0) and every fermion mass following the Higgs value (d_me = d_m̂ = d_δm = d_h). Then α_A = d_g + (d_h − d_g)(Q_m̂ + Q_δm + Q_me)_A: our f_A − f_B is their charge difference. Gate: their Table 1 is reproduced to 0.2 % for seven elements. Using the full charges (eqs. 73 to 75) the Ti−Pt difference is −2.83 × 10⁻³ (their simplified eq. 87 gives 3.33 × 10⁻³ in magnitude).
- **N2 (computed).** MICROSCOPE's η(Ti, Pt) = [−1.5 ± 2.3 ± 1.5] × 10⁻¹⁵ (Touboul et al. 2022, arXiv:2209.15487 **[abstract]**), at |central| + 2σ, gives |d ln(v/Λ)/dU| < 2.5 × 10⁻¹² (by DD eq. 112 this is the rate at which the ratio of the two scales may follow the Newtonian potential).
- **N3 (computed).** Between the Earth's surface and infinity v/Λ differs by less than 1.7 × 10⁻²¹; in the Sun's field at 1 au by less than 2.4 × 10⁻²⁰.
- **N4 (computed, conditional).** If ln(v/Λ) moved by 0.02 since recombination (the size C-0011 of mass-confusion quotes) while the field moved by Δφ = 1 (reduced Planck units), the universal coupling must satisfy |d_g*| < 8.7 × 10⁻¹¹: d_g must cancel −0.093 (d_h − d_g) to 3.3 × 10⁻⁸. For Δφ = 0.1, to 3.3 × 10⁻¹⁰. (Damour and Donoghue's dimensionless field is the canonical field divided by √2 reduced Planck masses; their couplings here are d_q = √2 Δ/Δφ.) *Noted (2026-12-25): the condition is necessary, not sufficient. d_g* approximates the Earth's charge; tuned in full, the target is about −0.081 (d_h − d_g), not −0.093. The Sun's charge then stays at about −0.03 (d_h − d_g) and free fall toward the Sun excludes this coupling for a long-range unscreened field (note at N4 in [theory.md](#ch-theory)).*
- **N5 (computed).** One table of what each kind of measurement allows for ln(v/Λ), using d ln(m_e/m_p) = 0.952 d ln(v/Λ) (the proton's quark-mass fraction 0.048, DD eq. 64; this counts only the u and d quarks, and with the strange quark, FLAG 2024 fractions 0.093 to 0.109, the factor is about 0.91 to 0.89 and the bounds from clocks and quasars weaken by 5 to 7 %, not included below):

| Measurement | Bound on the shift of ln(v/Λ) | Source **[abstract]** |
|-----------------|------------------------------------------------|-----------------------------------|
| free fall, Ti−Pt | < 2.5 × 10⁻¹² per unit potential | Touboul et al. 2022 |
| Yb⁺ against Cs clocks, coupling to potential | < 1.0 × 10⁻⁶ per unit potential | Lange et al. 2021, arXiv:2010.06620, PRL 126, 011102 |
| Yb⁺ against Cs clocks, drift today | < 1.04 × 10⁻¹⁶ per year | same; computed from the measured frequency ratio −3.1(3.4) × 10⁻¹⁷ per year at fixed α and Yukawa couplings |
| H₂ absorption in quasars, z = 2.0 to 4.2 | < 5.3 × 10⁻⁶ in total (3σ) | Ubachs et al. 2016, arXiv:1511.04476, Rev. Mod. Phys. 88, 021003 |
| methanol absorption in one galaxy, z = 0.89 | < 4.2 × 10⁻⁷ in total (2σ; one sight line) | Kanekar et al., arXiv:1412.7757 |
| ¹⁴⁹Sm resonance in the Oklo reactor, 1.8 billion years ago | < 4 × 10⁻⁹ in total (2σ), if the shift does not oscillate, counting u and d quarks only (no strange-quark term) and taking the solution with no shift (another allows about 1 × 10⁻⁸) | Flambaum and Wiringa 2008, arXiv:0807.4943 (passages read in EUREKA R309, outside this repository) |
| primordial helium, nucleosynthesis | between −3.5 × 10⁻³ and +7 × 10⁻³ (about 2σ), if the deuteron binding in units of Λ falls as the quark mass rises (d ln(B_D/Λ)/d ln(m_q/Λ) ≤ −0.41), with α, the Yukawa couplings, G_N Λ², the baryon-to-photon ratio and three neutrino species held fixed and the strange quark and the errors of the matrix left out; one 2024 calculation still allows 1 %. N12 quotes other windows, on δv/v with other premises | EUREKA R315 (E-270), outside this repository, from the matrix of Dent, Stern and Wetterich 2007, arXiv:0705.0696, and deuteron calculations (passages read there) |
| CMB with BAO, z ≈ 1100 | < 1.9 × 10⁻² in total (m_e alone varied, central +0.0039 ± 0.0074) | Hart and Chluba 2018, arXiv:1705.03925, MNRAS |

**What bridge 2 decides.** The free-fall bound is five to six orders stronger than the clocks on the same coupling, as DD foresaw for α. A shift of v/Λ of a few percent at recombination is not excluded by the CMB with BAO at 2σ, but it must fall by a factor of more than 3,000 by z ≈ 4 (quasars), and the field that carries it must have a universal coupling tuned to zero to about 3 parts in 10⁸ or better (N4). The core of the theory (O6) is thus bounded: **any non-universal breaking of scale today is below 2.5 × 10⁻¹² per unit potential; with a coupling linear in the field a cosmological one needs a switch-off and a tuning, both stated as numbers (for a quadratic coupling see N12).** *Noted (2026-12-25): a switch-off and a tuning are not sufficient; for a long-range unscreened field free fall toward the Sun excludes the tuned coupling (note at N4 in [theory.md](#ch-theory)).* Novelty: *known* mechanism (DD; Uzan); the table and the tuning number for the recombination electron are this repository's arithmetic, not searched for as prior art.

**Caveats.** (i) In DD's framework a change of v with a fixed high-scale QCD coupling also changes Λ through the heavy-quark thresholds; the model here treats v and Λ as independent and so bounds the combination that moves relative to Λ. (ii) The CMB row varies m_e alone; in the two-origin model the proton moves by 4.8 % of the shift as well, which is neglected there. (iii) All bounds except DD and the Oklo and helium rows are from abstracts.

## 4. Bridge 4: the trace anomaly (done 2026-12-07, one loop)

[`proofs/anomaly.py`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/anomaly.py). A1: a mass made by dimensional transmutation satisfies M = −β ∂M/∂g, so by Feynman–Hellmann it is entirely the β-function (gluon) term of the trace; this is the textbook statement that the nucleon mass is the trace anomaly **[memory]**, re-derived from B6. A2: for m = aΛ + bv the anomaly term and the classical mass term return the two origins of S2 separately: the decomposition used by N1 to N5 is the decomposition of the trace. A3: a plasma with p = T⁴F(g(T)) has ε − 3p = T⁴ β F′(g), the "interaction measure" of thermal field theory **[memory]**; hence the epoch above the electroweak transition is not traceless. This corrects the reading of the session of 2026-12-07 ("matter does not tick in the desert"): the classical clock stops, the quantum one does not. Time-matters issue #37 is told.

## 5. Bridge 3: fixed against dynamical structure (done 2026-12-07)

[`proofs/absolute.py`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/absolute.py). Giulini 2007, arXiv:gr-qc/0603087, Lect. Notes Phys. 721, 105, **read in full**: Definition 7 ("Any field which is either not dynamical or whose solutions are all locally diffeomorphism equivalent is called an absolute structure"); Moser's theorem, by which "the metric volume elements modulo constant factors are absolute elements in pure gravity"; Geroch's counterexample (nowhere-vanishing vector fields are all locally equivalent, so a fluid's four-velocity would count as absolute), which shows the definition is not final.

- **F1** re-derives the local half of Moser's statement: a density is set to 1 by y₁ = ∫ρ dx₁. A single scale has no local content.
- **F2**: a ratio of two scales is a scalar and survives every change of description; this is the precise sense in which time-matters D3-008 ("only differences between kinds of matter are observable") is a statement about absolute structure.
- **F3**: the Standard Model with gravity holds two dimensionless ratios fixed, v/M_Pl and Λ_QCD/M_Pl; they are absolute structures by the first clause of Definition 7.

**What it decides.** Of the three outcomes written in plan.md before the work, the first holds: exactly one dimensionful scale (M_Pl) is fixed once units are chosen, and the principle's content is the demand that the two ratios be fields. The second (a second fixed scale) does not occur. The third (no workable definition) holds in part: Geroch's example shows Definition 7 can misclassify, so the selection rule is applied here only to scalar ratios, where it is unproblematic. **The principle is a selection rule that cannot be refuted by a null result; O6 is the testable part.**

## 6. Bridge 6: the closure premise, and the first derivation (2026-12-07)

[`proofs/closure.py`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/closure.py). Kaloper and Padilla 2014, arXiv:1309.6562, Phys. Rev. Lett. 112, 091304, **read in full**. Their eq. (3), M²_Pl G^μ_ν = T^μ_ν − ¼δ^μ_ν⟨T⟩, with ⟨·⟩ the 4-volume average over the whole history, finite only for a universe finite in space-time; "the universe will collapse in the future" is their stated consequence.

- **C1 (bridge).** Averaging the trace of eq. (3) gives ⟨R⟩ = 0; the premise that T4 had to assume is a theorem inside sequestering, and Λ = κ⟨T⟩/4 follows.
- **C2 (bridge).** A constant vacuum energy drops out exactly.
- **C3 (ours).** P1 turns ⟨T⟩ into the Compton phase of all matter: Λ_res = −(κħ/4)Φ/V₄. The sign follows from T1: any source with p ≤ ρ/3 gives T ≤ 0.
- **C4 (ours).** Averaged over the history so far, |Λ_res|/Λ_obs = 0.41 (t₀H₀ = 0.951, H₀∫a³dt = 0.268).

**What it decides.** For the optional hypothesis ΔΛ = 0 (global sequestering), O5 stops being a postulate. There P1, P2 and O5 together give a statement that connects the clock of matter to the vacuum curvature: Λ is set by how much all matter has ticked, per unit 4-volume. The magnitude is right to within a factor of order one over the history so far; the sign is opposite to the observed dark energy, so with ΔΛ = 0 the present acceleration is not the residual Λ. **Novelty, after a search on 2026-12-07:** the relation Λ ∝ ⟨T⟩ is Kaloper and Padilla's; the negative sign for homogeneous fluids with w < 1/3 is Avelino's (arXiv:1410.4555); the size is Lombriser's (arXiv:1901.08588, read in full: "an immediate collapse at the current epoch would account for 81% of the observed value" with the factor ½ of his framework, i.e. 0.41 with ¼; now a test). Lombriser also shows that averaging over isolated collapsing cells rather than the homogeneous background gives a positive Ω_Λ = 0.704, so C3's sign holds for the homogeneous average only. Ours is only the reading of ⟨T⟩ as the Compton phase of all matter.

## 7. Synthesis: sequestering and the selection rule (2026-12-07, ours)

[`proofs/synthesis.py`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/synthesis.py). Matter in Kaloper and Padilla's action couples to λ²g; every physical mass is λm (G1). λ therefore carries no composition-dependent charge and no equivalence-principle signal (G2). Of the two ratios that F3 found fixed, sequestering turns the overall one into a quantity set by the history and leaves v/Λ_QCD alone (G3). The selection rule is thus met in the half that observation cannot reach and left open in the half that N2 bounds to 2.5 × 10⁻¹² per unit potential. What remains for the theory to supply is a dynamics of v/Λ_QCD, already priced by N4.

## 8. Self-consistent histories (2026-12-07; H1, H4 to H6 ours, H2 and H3 Avelino's)

[`proofs/selfconsistency.py`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/proofs/selfconsistency.py). Under sequestering the residual Λ is the average of the history it shapes. For dust: flat space gives x = |Λ|/(κ⟨ρ⟩/4) = 2 for every Λ (H1, exact), so no flat history closes on itself; a closed cycloid with Λ = 0 gives x = 0 (H2); in between, closed space with Λ < 0 reaches x = 1 at a unique point, u* = (|Λ|/3)/(k/a²_max) = 0.938 (H3). **Prior art found and read in full:** P. P. Avelino, "Vacuum energy sequestering and cosmic dynamics", arXiv:1410.4555 (2014), computes closed self-consistent histories for one fluid of constant w; his Fig. 5 is our ratio as a function of w, with analytic limits 3 and −2/3. `avelino_ratio(w)` reproduces that curve (monotonic; 2.69 at w = −0.3, 0.938 at w = 0, 0 at w = 1/3, −0.649 at w = 0.9) and is a test. H3 is therefore *known*; only H1 (the exact flat value x = 2) and the reading through P2 are ours.

Radiation added (H4, `u_star_with_radiation`): u* = 0.938 at r = a_eq/a_max = 0, 0.9377 at r = 10⁻⁴, 0.912 at 10⁻², 0.283 at 1. For a turnaround not earlier than today r ≤ 1/3400, so radiation changes u* by at most 0.09 %.

**Flat and open excluded (H5, H6), 2026-12-07.** Kaloper and Padilla 2014 (arXiv:1406.0711, read in full) write the self-consistency condition as their eq. (45), Λ_eff = −(1 − 3w)∫dt a³ρ / (4∫dt a³): the same as ours. For k ≤ 0 and −1 < w < 1/3 they show a recollapse exists for each Λ_eff < 0 and then state that the combination solving (45) "as we see exists". It does not. For k = 0 the solutions form one family under rescaling, so the ratio x = |Λ|/(κ⟨−T⟩/4) is a pure number: with a³ = sin^p(Ωt), p = 2/(1+w), and the Wallis ratio ∫sin^{p−2}/∫sin^p = p/(p−1), x = 2(1 − w)/(1 − 3w). That equals 1 only at w = −1 (H5, symbolic; checked numerically at four w). For k < 0 and dust, x > 2 for every Λ (H6). Closure therefore *requires* k > 0 for any single ordinary fluid. Their paper's own conclusion ("we now require the universe to be spatially closed") stands, now as a necessity rather than one option among compact spaces. A compact flat space (a torus) is excluded too.

**The fork in sequestering (C5), 2026-12-07.** The local formulation (Kaloper, Padilla, Stefanyszyn and Zahariade, arXiv:1505.01492, read in full) adds a term ΔΛ = κ²⟨R⟩/4 fixed by ratios of 4-form fluxes. It is "a priori completely arbitrary, and must be fitted to observations"; with ΔΛ > 0 the universe may expand forever. Every result of sections 6 and 8 except C2 assumes ΔΛ = 0: the global version, or the local one at that value. This is a fork: **with ΔΛ = 0**, O5 predicts (closed space, a future collapse, today's acceleration a transient, Λ_res ≤ 0 from ordinary matter); **with ΔΛ free**, O5 cancels vacuum energy and predicts nothing about Λ. The principle can decide between them only if ΔΛ counts as an absolute structure. It does not in Giulini's sense: a flux constant differs between solutions, so it is not fixed. So the principle does not decide; the theory takes the local form as its base and the global one as an optional hypothesis (status of 2026-12-24).

**What a positive Λ needs (H7).** With ΔΛ = 0, ⟨T⟩ > 0 is needed for Λ > 0, so the 4-volume-weighted history must be dominated by matter with p > ρ/3. In a closed dust history the share of a fluid of state w at turnaround that makes Λ = 0 is 2.8, 0.89, 0.20 and 0.020 of the dust for w = 0.4, 0.5, 0.7 and 0.9. It falls to zero as w → 1, where the average diverges (Avelino notes this). Today's matter has p ≪ ρ/3, so in the global version today's acceleration cannot be a residual Λ. It must be a transient that turns over before the turnaround, as Kaloper and Padilla say. That is now quantified.

**The curvature bound (H8).** Planck 2018 VI (arXiv:1807.06209v4, eq. 47b, read for this number) gives Ω_K = 0.0007 ± 0.0019 at 68 % with lensing and BAO, so Ω_K ≥ −0.0031 at 2σ. Under the global choice space is closed (Ω_K < 0), and H3 at the turnaround gives |Λ_res| = 3u* k/a²_max < 3u*(−Ω_K)H₀². Hence |Λ_res|/Λ_obs < 0.0042. The assumption is that the transient dark energy has decayed before the turnaround and the turnaround lies in the future. C4 (0.41 over the history so far) is not in tension with this: the future 4-volume, near the turnaround, dominates the average and dilutes it.

**A rolling scalar at the crunch (H9).** Avelino 2014 (sec. III.B) shows that a linear quintessence potential reaches the crunch kinetic-dominated and makes Λ infinite, and remarks that this "does not happen in general". In a collapse, however, the kinetic energy of a homogeneous scalar grows as a⁻⁶, faster than dust (a⁻³) and faster than any power-law potential, whose force grows only as a power of ln(t_c − t). Kination is therefore self-consistent at the crunch (proved), and ∫T a³ dt diverges like ln(1/a). This was checked numerically for V = m²φ²/2 in a closed dust universe: the integral rises by 0.976 per decade of a. *Correction, same day:* Kaloper and Padilla 2014 (after their eq. 30) already note that for w = +1 "the divergence is at most logarithmic" and cut it off at the Planck density. With that cutoff the integral is finite, so "no scalar may be rolling at the crunch" (the first wording, kept in git history) was too strong. What remains is a price. In the example the scalar overtakes all the dust of the collapse (−4.53) about 4.3 decades of a below 0.1, and some 20 decades separate kination onset from the Planck density in a universe like ours. ⟨T⟩ is then dominated by the scalar, positive, and the history with Λ_res ≈ 0 is not self-consistent. Whether one with large positive Λ_res is (it would oppose the collapse) is not computed. Standing: disfavoured, not excluded. *Superseded the same day by H10 below.* Kaloper and Padilla 2015 ("'The End'", arXiv:1409.7073, footnote 4) say the cut-off singular contributions are "small in big universes"; H10 finds they can set the residual's sign (review.md, R23).

**The self-consistent solve (H10).** The closed dust + scalar history (V = m²φ²/2 with m = 1 in units of the turnaround curvature, i.e. a light field) is integrated from the turnaround in both directions to a density 10¹⁰ times that of the turnaround. The field is then kinetic-dominated (fraction > 0.9997), so |H|a³ is constant, and the rest of ∫T a³dt up to the cutoff is added analytically. Then Λ = ⟨T⟩/4 is solved for. A solution exists at every cutoff tried. Λ_res = −1.70, −0.52, −0.06, +0.26, +0.47, +0.59, +0.84 and +0.88 (in k/a²_max) for cutoffs 10¹⁰, 10²⁰, 10²⁵, 10³⁰, 10³⁵, 10⁴⁰, 10⁸⁰ and 10¹²⁰. The initial field speed barely matters (+0.883 at rest, +0.895 at φ̇ = 0.2). Three consequences:

1. H9's "disfavoured" is withdrawn.
2. The sign statement of C3 holds for fluids, not for a light scalar that reaches the singularities.
3. The residual Λ of global sequestering acquires a logarithmic dependence on the Planck cutoff, through the stiff ends of the history.

**Other masses (H10 widened).** With V(φ₀) held at 0.045 and cutoff 10¹²⁰: m = 0.3 gives Λ_res ≈ +0.96 (the root sits next to the edge where the history stops collapsing, 4-volume 10.5 against 2.2 for m = 1); m = 1 gives +0.884; m = 3 gives about +0.60; m = 10 gives a negative root, near −0.5. For m = 10 the mismatch is not monotonic in Λ, because the phase of the field's oscillations at the turnaround matters, so that value is rough. The trend is physical. A heavy field oscillates like dust until the collapse makes H exceed m, so its stiff tail starts later and weighs less (|H|a³ is smaller). The sign of the residual therefore turns negative again for fields heavier than a few times the turnaround curvature scale. A light field is what makes it positive. A quartic potential (λ = 1, V(φ₀) = 0.045 as before; kinetic fraction above 0.9998 at 10¹⁰) gives about −1.8 at a cutoff of 10¹⁰ and about +0.97 at 10¹²⁰ (between 0.97 and 0.98, just below the recollapse edge, which for this potential is at 0.9863: H11's bound holds here too; a test). The pattern does not depend on the potential being quadratic. (`h10_quartic_root`, a test.)

**What the principle says about the cutoff (a reading, 2026-12-07).** The fifth change of description is the change of the renormalisation scale. B7 showed that a quantity that moves when the regulator moves (with everything physical held fixed) is not objective. H10's residual Λ moves with ln ρ_cut. If the cutoff is a regulator, a stand-in for unknown physics at the Planck density, then by the principle H10's sign is not yet an objective statement: it becomes one only when the bang and crunch are described by physics rather than cut off. If the cutoff is physical (classical gravity really ends there), the sign is objective and positive. The principle thus turns H10 into a demand: global sequestering needs a description of the singular ends before its residual Λ has a sign.

The magnitude stays tiny: with H8's argument, |Λ_res|/Λ_obs < 0.884 × 0.0031 / (3 × 0.685) ≈ 0.13 %.

## 8b. The space of theories (2026-12-08)

| Piece | Source | Standing |
|----------------------------------------|------------------------------------|------------------------|
| The cGh cube, its eight corners and its edges as limits (L1, L2) | Bronstein; Zelmanov 1967; Okun 1991; a hypercube with k, Okun 2002; Milgrom's a₀ proposed as a constant, 2024 | known; re-derived |
| A fourth axis ε for varying ratios of scales; Models A, A′, B; the fold of the corners without gravity (L3, L4) | ours, built on the Damour–Donoghue form already used in N2 | not found in two web searches (described in [theory-space.md](#ch-theory-space), section 1); not claimed new beyond that |
| The Newtonian corner of objectivity: absolute time with composition-dependent fall (L4) | the free-fall side is the known equivalence-principle signal of varying constants (Damour–Donoghue); placing it on the cube is ours | known physics, new placement |
| Time carried as count × Compton time (L5) | P1 restated | restatement |
| The desert as the edge QFT → quantum gravity, the coordinate μ missing from the cube (L6) | ours; the flow is SEED's, the meter DESSERT's | arithmetic and limits; the reading is ours |
| Who fills the edge: F1 met by a boson, F2 by none of the residents studied (L7) | DESSERT P3, P4, P9, P10; SMASH is Ballesteros, Redondo, Ringwald and Tamarit | DESSERT's result, reproduced here with SEED's flow; not ours |

## 9. Standing of each proposition after the bridges

| Proposition | Novelty |
|---------|------------------------------------------------------------------------------------------------|
| B1 to B7, T1 to T3, T5, D1 | known (textbook); re-derived |
| S1, S4 | known (dimensional analysis; time-matters D3-008, ARC-058) |
| S2, S3 | known mechanism (varying-constants and dilaton literature, read as abstracts); the completeness statement is ours and holds only in the two-origin model |
| T4 | known (sequestering), conditional on a premise not derived |
| D3 | reproduces SEED's row E1 |
| D4 | a remark; no search made |
| N1 | known (DD), re-derived as a mapping; N2 to N5 arithmetic on published bounds |
| A1 to A3 | known (trace anomaly; interaction measure), re-derived at one loop |
| C1, C2 | known (Kaloper and Padilla), re-derived |
| C3 | the reading is ours; the sign rule (negative for w < 1/3, positive for w > 1/3) is already in Kaloper and Padilla 2014 and in Avelino 2014 |
| C4 | known (Lombriser 2019), reproduced as a gate. His positive cell-wise Λ is obtained in a framework with a free classical Λ (his eq. 8), i.e. on the ΔΛ-free side of C5 |
| H1 | ours (a corollary; Avelino treats closed models only) |
| H2, H3 | known (Avelino 2014), reproduced as a gate |
| H4 | ours (radiation with dust; Avelino has one fluid at a time) |
| C5 | bridge (KPSZ 2016) |
| H8 | ours, under the stated assumption; the curvature is Planck's |
| H10 | ours; three potentials (m²φ²/2 with m = 0.3 to 10, λφ⁴/4, and V₀e^(−φ)) and two initial states; the analytic tail beyond 10¹⁰ checked against direct integration to 10¹⁶ |
| H9 | ours, corrected: the logarithm and the Planck cutoff are in KP 2014; the price (scalar overtakes dust after ~4 decades) is ours; Avelino has the linear case without a cutoff. That kination is the late-time attractor of a collapse for non-ekpyrotic potentials is known in the bouncing-cosmology literature (not read here) |
| H7 | the thresholds are ours; the logarithm at w = 1 is in KP 2014 (with a Planck cutoff) and Avelino 2014 |
| H5, H6 | ours (global version, or ΔΛ = 0); H5 contradicts a sentence of Kaloper and Padilla 2014 (existence for k ≤ 0), and sharpens their group's 2017 condition of compact sections to k > 0 for ordinary fluids. Search of 2026-12-07: one web search for the statement, and D'Amico, Kaloper, Padilla, Stefanyszyn, Westphal and Zahariade, "An étude on global vacuum energy sequester", arXiv:1705.08950 (2017), read in full. They restate that the constraint selects "spatially compact sections" with a Bang and a Crunch, and that "infinite universes are solutions too", with vanishing matter scales. Neither says that a finite flat or open history has no solution. Not found as prior art; still to be checked against KP's own replies |
| G1, G2 | follow directly from Kaloper and Padilla's coupling; G3 (the counting against F3) is ours |
| F1 to F3 | known (Moser; absolute structures; dimensional analysis); the reading of D3-008 as a statement about absolute structure is ours |
| H11 | ours: the principle (change 5) applied to its own singular ends; numerical, two potentials |
| H13 | ours, numerical; that slow roll is a forward attractor is known |
| H12 | the bounce model is imported (loop quantum cosmology); that it acts as a cutoff at exactly 4ρ_c is ours as a calculation, and no search was made |
| C6 | ours as a statement; the identity itself (a volume-weighted mean) is elementary |
| E1 to E7 | E1 to E1c, E3, E7: elementary; E2: known (Dicke 1962); E4: follows from KPSZ 2016; E5, E5b: elementary with an imported evaporation law; E5c: elementary, not found stated in one search; E6: known (von Laue); E6b: known (quantum virial theorem); E6c: elementary, an illustration of E6's condition; E6d: known (Dirac–Coulomb virial theorem) |
| N6 | arithmetic on published numbers (Fadeev, Berengut and Flambaum 2021; Zhang et al. 2024; Lange et al. 2021) |
| N7 to N10 | calculations of a known kind (ultralight and decaying scalar fields, the Damour–Nordtvedt attractor) for this ratio; no search was made for these specific bounds; N9 and N10 are estimates; N7 to N11 assume a coupling linear in the field, N12 treats the quadratic case (the axi-Higgs model, Fung et al. 2021), which allows the shift with no decay |

Nothing in this repository is marked *new*.


# Plan {#ch-plan}

The order of work, set on 2026-12-07 at the author's direction: **first bridges to established subjects, then derivations of our own.** One step is one branch `research/<topic>`; a step ends with propositions in `proofs/`, a row in the README, and this file updated with what the step opened.

## Done

| Step | Branch | Outcome |
|-----------|------------|-----------------------------------------------------------------------------|
| 0. Statement and first proofs | `main` | the principle, O1 to O6, propositions S, T, D |
| 1. Bridges for the five changes of description | `research/bridges` | B1 to B7; the five share one shape (a group and its orbits); changes 2 and 5 are one change; S2 and S3 are known physics; invariance alone has no content (see [bridges.md](#ch-bridges)) |
| 2. Numbers for the core | `research/core-numbers` | N1 to N5: our f_A − f_B is Damour–Donoghue's charge difference (gate 0.2 %); MICROSCOPE bounds d ln(v/Λ)/dU < 2.5 × 10⁻¹²; a few-percent shift at recombination must fall by > 3,000 by z ≈ 4 and needs its universal coupling tuned to ~10⁻⁷ (3 × 10⁻⁸ in N4 as it stands; noted 2026-12-25). The fork's first row is taken: a window remains, at a stated price. *Noted (2026-12-25): for a linear, long-range, unscreened field this window is closed by free fall toward the Sun (notes at N4 and N10 in [theory.md](#ch-theory)).* |
| 3. The trace anomaly | `research/trace-anomaly` | A1 to A3: M = −β ∂M/∂g; both origins of mass sit in the trace; a plasma has ε − 3p = T⁴βF′(g) ≠ 0, so "the desert does not tick" was wrong |
| 4. Duration | `research/duration` | P1 to P3: ∫(−T) d⁴x = Σ mᵢτᵢ for classical point matter, any motion; massless matter gives 0. O2 is a theorem there |
| 5. Absolute structures (bridge 3) | `research/next-plan` | F1 to F3 (Giulini 2007 in full): one scale is locally absolute, a ratio is not; the SM with gravity fixes exactly two ratios. Outcome: the first row of the table below, "one fixed scale, M_Pl" |
| 6. Closure (bridge 6) | `research/closure` | C1 to C4 (Kaloper–Padilla in full): ⟨R⟩ = 0 follows; Λ = −(κħ/4) Φ/V₄ (Compton phase of all matter); 0.41 of Λ_obs over the history so far. C4 later found to be Lombriser's figure (gate) |
| 7. Synthesis | `research/synthesis` | G1 to G3: sequestering makes m/M_Pl historical and universal (no equivalence-principle signal); one absolute ratio, v/Λ_QCD, is left: the one O6 bounds |
| 8. Self-consistent histories | `research/selfconsistency` | H1: no flat dust history reproduces its own Λ (x = 2 exactly). H2, H3: closed ones do, u* = 0.938; prior art Avelino 2014 (read in full, now a gate) |
| 9. Radiation | `research/radiation` | H4: radiation changes u* by at most 0.09 % for a turnaround not before today |
| 11. Flat and open excluded | `research/flat-excluded` | H5 (exact): flat, one fluid, −1 < w < 1/3 gives x = 2(1−w)/(1−3w) > 1; H6: open dust x > 2. Contradicts KP 2014's existence claim for k ≤ 0; closure needs k > 0 |
| 12. Local sequestering | `research/local-sequestering` | C5: the local version adds a free ΔΛ = κ²⟨R⟩/4; every prediction of O5 assumes ΔΛ = 0. The principle does not decide the fork (a flux constant is not absolute) |
| 13. Positive Λ | `research/positive-lambda` | H7: with ΔΛ = 0 a positive residual Λ needs matter with p > ρ/3 at turnaround (89 % of the dust for w = 1/2); exactly stiff matter makes the average grow logarithmically (finite with KP's Planck cutoff). Today's acceleration is not the residual Λ in the global version |
| 14. Curvature bound | `research/curvature-bound` | H8: with Planck's Ω_K ≥ −0.0031 (2σ), \|Λ_res\| < 0.42 % of Λ_obs, assuming the transient has decayed before the turnaround |
| 15. Rolling scalar at the crunch | `research/scalar-crunch`, corrected on `research/scalar-crunch-cutoff` | H9: a scalar driving the collapse makes ∫T a³dt grow like ln(1/a); with KP's Planck cutoff finite but dominant (overtakes the dust after ~4 of ~20 decades). Disfavoured, not excluded; the self-consistent solve with large positive Λ_res is the next computation |
| 16. Scalar, solved self-consistently | `research/scalar-selfconsistent` | H10: with a Planck cutoff a self-consistent closed history exists; Λ_res = +0.88 k/a²_max at 10¹²⁰, crossing zero near 10²⁶; H9's "disfavoured" withdrawn; the residual depends logarithmically on the cutoff |
| 17. Translation Einstein ↔ objectivity | `research/translation`, `research/translation-general` | E1, E1b, E2 to E4 and [correspondence.md](#ch-correspondence): dictionary, where it is exact (constant scale ratios, Λ measured), where the theories differ (O6, the global O5), and the edge cases where it stops (singularities, Planck regime, quantum states, bound clocks, horizons) |
| 18. Review | `research/review-r13-r16`, `main` | [review.md](#ch-review) rounds 1 and 2: 16 findings, an automatic README-to-proofs check; H10 widened in mass |
| 19. Edges of the translation | `research/bound-clocks`, `research/horizon`, `research/cutoff-bound` | E5 (Hawking lifetime in ticks), E6 (bound clocks read the total mass), H11 (at the singular ends the objective content is a bound); review rounds 3 and 4 |
| 10. Prior art for the closure | `main` | Lombriser 2019 and Avelino 2014 read in full; C4 and H3 known, kept as gates; the sign of Λ depends on the average taken (homogeneous: negative; Lombriser's cells: positive) |

## The tree to complete the thesis (prepared 2026-12-08)

**The thesis, as the documents state it.** An objective theory contains no absolute structure except the causal class. General relativity is its sector with changes 2 to 5 frozen (E7); outside that sector it differs in O6 (and in O5, global form) and is silent at the edges. **Completing the thesis** means: (I) the statement is exact and internally consistent; (II) the correspondence with Einstein is complete where it is claimed; (III) what differs is a prediction with a number, a test and a refuter; (IV) the one open choice (O5) is made; (V) the foundation O4 is either derived or demoted; (VI) the gap (quantum gravity, μ) is stated as a gap, not covered; (VII) the work survives outside readers. Each leaf is one branch `research/<id>`, with the expected outcome written before computing. Colours: green, done; blue, can start now; yellow, needs a full text the author is obtaining; red, the author's decision; grey, needs an outside party.

```mermaid
flowchart TD
  classDef done fill:#d9f2df,stroke:#008a17,color:#191919
  classDef now fill:#dbe9fb,stroke:#257de0,color:#191919
  classDef text fill:#fdf0cf,stroke:#f2a600,color:#191919
  classDef owner fill:#fbdada,stroke:#ec4647,color:#191919
  classDef ext fill:#ececec,stroke:#8a8a8a,color:#191919

  T(["THESIS<br/>no absolute structure<br/>except the causal class"])

  T --> I["I. The statement is exact"]
  T --> II["II. Correspondence complete"]
  T --> III["III. The difference is testable"]
  T --> IV["IV. The open choice is made"]
  T --> V["V. The foundation O4"]
  T --> VI["VI. The gap is stated"]
  T --> VII["VII. It survives readers"]

  I --> I1["I1 postulates O1 to O6 and the rule:<br/>one axiom list, independence<br/>of each shown or marked"]
  I --> I2["I2 a formal model: action with<br/>m(φ), the five changes as groups<br/>(B1 to B7 gathered)"]
  I --> I3["I3 consistency: no two<br/>propositions contradict<br/>(automatic check extended)"]
  class I1,I2,I3 now

  II --> II1["II1 E1 to E7 done"]
  II --> II2["II2 Newtonian limit L12 done"]
  II --> II3["II3 exact solutions:<br/>Schwarzschild, FLRW, de Sitter<br/>with ε ≠ 0 (not done)"]
  II --> II4["II4 gravitational waves,<br/>rotating and charged black holes<br/>(not examined)"]
  II --> II5["II5 perturbations: does ε ≠ 0<br/>change the CMB spectrum?"]
  class II1,II2 done
  class II3,II4,II5 now

  III --> III1["III1 O6 priced: N2, N5, L9 done"]
  III --> III2["III2 Model B derived in shape L8 done;<br/>amplitude: the scale M*"]
  III --> III3["III3 pick M*: tied to M_Pl or free?<br/>decides whether the corners fold"]
  III --> III4["III4 next test: 229Th nuclear clock (N6),<br/>two-element atom interferometer (L13)"]
  III --> III5["III5 Damour–Donoghue full text:<br/>check the charges q_H"]
  class III1,III2 done
  class III3,III4 now
  class III5 text

  IV --> IV1["IV1 both forms worked out (C5, H1 to H10)"]
  IV --> IV2["IV2 DECISION-O5: global or local"]
  IV --> IV3["IV3 after the decision: drop or keep<br/>H-series as the main line"]
  class IV1 done
  class IV2 owner
  class IV3 now

  V --> V1["V1 what F2 says L14 done"]
  V --> V2["V2 F1 met by bosons L7,<br/>F2 by two residents L11 done"]
  V --> V3["V3 P13: check L11 with DESSERT's<br/>pipeline (their rules)"]
  V --> V4["V4 Shaposhnikov–Wetterich full text:<br/>what they derive and what they assume"]
  V --> V5["V5 decide: O4 stays a postulate<br/>or is demoted to a hypothesis"]
  class V1,V2 done
  class V3 ext
  class V4 text
  class V5 owner

  VI --> VI1["VI1 map with μ L6 done"]
  VI --> VI2["VI2 the unknown corners:<br/>quantum gravity, quantum objectivity"]
  VI --> VI3["VI3 a fifth level?<br/>indefinite causal order:<br/>literature, then a statement"]
  VI --> VI4["VI4 hidden-sector statement N7 to N11 (linear coupling only; N12 for quadratic)"]
  class VI1 done
  class VI2,VI3 now
  class VI4 owner

  VII --> VII1["VII1 document released:<br/>v0.2.0 done"]
  VII --> VII2["VII2 outside readers:<br/>a short note for a specialist<br/>in varying constants"]
  VII --> VII3["VII3 a preprint of the correspondence<br/>(E1 to E7) and the space of theories"]
  VII --> VII4["VII4 answer the review,<br/>record every objection"]
  class VII1 done
  class VII2,VII3,VII4 ext
```

**Order.** The branches that unblock the most come first:

1. **III3** (the scale M*), because it decides whether the corners without gravity fold, which the map, the hypothesis graph and the README conclusions all rest on. Expected: the principle does not fix it; the answer is a stated choice with its two consequences, not a derivation.
2. **I1 to I3** (one axiom list, a formal model, consistency), because everything else cites them. Expected: the independence of O4 and O5 from the rule holds; O6 is the only member that does not need a further postulate.
3. **II3** (exact solutions with ε ≠ 0). Expected: de Sitter and FLRW reduce to E-series results; Schwarzschild gets a correction of order d·f·U, bounded by L9.
4. **VI3** and **III5, V4** when the full texts arrive.
   *2026-12-25: IV2 is settled. The local form is the base and ΔΛ = 0 is a named option (decided under the owner's delegation).*
5. **IV2, V5, VI4** are the author's; each is a one-line decision, and the tree marks which leaves wait on them (IV3, the shape of the final text).
6. **VII2 to VII4** last: a thesis is complete when someone else has tried to break it and the objections are recorded.

**What would stop the thesis.** A free-fall or clock result outside the L9 bound, with the sign Model B predicts (then the sourcing is wrong, not the principle); a dark energy still exactly constant at the turnaround (refutes the global O5); a derivation of F2 from the principle, or a proof that it cannot follow (settles V5). Each is written next to its leaf above.

## Next (prepared 2026-12-08, evening): the plan as a graph

Each node is one branch `research/<id>`. An arrow means "needs the result of". Every expected outcome below is written before anything is computed. Colours: green, can start now; yellow, waits for a full text the author is obtaining; red, the author's decision; blue, the release.

```mermaid
flowchart LR
  classDef now fill:#d9f2df,stroke:#008a17,color:#191919
  classDef text fill:#fdf0cf,stroke:#f2a600,color:#191919
  classDef owner fill:#fbdada,stroke:#ec4647,color:#191919
  classDef rel fill:#dbe9fb,stroke:#257de0,color:#191919

  subgraph MAP["A. Finish the map"]
    A1["A1 Model B derived:<br/>a field sourced by the trace T<br/>gives φ = dU (L8)"]
    A2["A2 Newton–Cartan:<br/>the careful c → ∞ limit of L4 (L9)"]
    A3["A3 quantum Newtonian corner:<br/>atom-interferometer phase (L10)"]
    A4["A4 time across the ladder:<br/>clock precision vs free fall (figure)"]
    A5["A5 hypothesis map:<br/>O1–O6, C5/O5, L, D as a graph (figure)"]
  end
  subgraph EDGE["B. The desert edge"]
    B1["B1 what F2 means:<br/>β_λ = 0 as scale invariance at M_Pl"]
    B2["B2 two allowed residents:<br/>vev singlet + seesaw N, F1 and F2"]
    B3["B3 scan of λ_s"]
    B4["B4 proposal to DESSERT<br/>(a study P13, their rules)"]
  end
  subgraph TEXT["C. Full texts (being obtained)"]
    T1["T1 Damour & Donoghue 2010<br/>(full text)"]
    T2["T2 Okun 2002, the hypercube<br/>(full text)"]
    T3["T3 Shaposhnikov & Wetterich 2009<br/>(full text)"]
  end
  subgraph OWN["D. The author's decisions"]
    O5["O5 global or local"]
    HS["N7–N11 hidden-sector statement (linear coupling only; N12 for quadratic)"]
    SD["SEED README sentence on F2"]
  end
  R["v0.2.0<br/>review round 17, tag"]

  T1 --> A1
  A1 --> A2
  A1 --> A3
  A1 --> A4
  A3 --> A4
  T2 --> A5
  A4 --> A5
  T3 --> B1
  B2 --> B3
  B1 --> B4
  B3 --> B4
  B2 --> SD
  A5 --> R
  B4 --> R
  O5 -.-> A5
  HS -.-> A5

  class A1,A2,A3,A4,B1,B2,B3 now
  class A5,B4 now
  class T1,T2,T3 text
  class O5,HS,SD owner
  class R rel
```

Dotted arrows: the node can go ahead and leave a slot for the decision.

**What can start now, without the full texts.** A1 to A4 and B1 to B3 all run on what is already in the repository. A full text only upgrades the standing of a result, from "derived here" to "derived here and checked against the source". A1 waits for T1 only to compare conventions; B1 waits for T3 only to quote the motivation. *If the three works the author is obtaining are not T1 to T3, these three nodes are relabelled, not the graph.*

| Node | Question | Expected outcome (written before computing) | Needs | Kind |
|---------|------------------------------------|---------------------------------------------------------|---------|---------|
| A1 | Is Model B assumed or forced? A light field coupled to the trace T obeys ∇²φ ∝ G T / c⁴; for static matter T = −ρc², so φ ∝ GM/rc². | Forced: Model B follows from coupling to T, which the principle already singles out (T1 to T5). L4 then stops being an assumption. Known physics (the Damour–Donoghue form); the link to T is ours. | — (T1 to compare) | symbolic |
| A2 | Does L4 survive the careful limit, Newton–Cartan instead of c → ∞ in the metric? | Yes: the composition-dependent force enters as an extra term in the Newton–Cartan connection; clocks agree, fall differs, as in L4. | A1 | symbolic |
| A3 | The open corner (ħ, G, ε): what does a quantum test see? A two-species atom interferometer measures Δφ = k Δa T². | Its bound on the same quantity is about 10³ weaker than MICROSCOPE's (atom interferometers reach η ~ 10⁻¹²). The corner becomes "worked out, not competitive"; its colour turns from yellow to green. | A1 | numerical |
| A4 | Time across the ladder: what each level predicts for the rate of two clocks, against today's precision (10⁻¹⁸). | Newton 0; SR v²/2c²; GR ΔU; objectivity (f_A − f_B) d ΔU. With N2's bound the last is below 10⁻²¹ near Earth: in Model B free fall beats clocks by about three orders. Clocks win only for a field not sourced by gravity (Model A′). | A1, A3 | numerical, figure |
| A5 | The hypotheses as a graph: postulates, what each implies, what each would be refuted by. | One root (the selection rule), one refutable leaf for local physics (O6), one for cosmology (O5 in its global form); O4 hangs on a separate branch with F2 cut (L7). | A4; slots for O5 and N7–N11 | figure |
| B1 | What does F2 mean in this theory? β_λ = 0 at M_Pl is the vanishing of λ's share of the trace anomaly there (A1 to A3). | F2 is the anomaly version of "no scale at the top"; it is motivated by the principle but not implied by it. Standing stays "postulate", now with a reason. | — (T3 to quote) | symbolic |
| B2 | The two residents DESSERT allows, together: a singlet with a vacuum value (raises λ) and a seesaw neutrino (lowers β). Can F1 and F2 both hold? | Yes, as in D4: two couplings for two conditions. But then nothing is predicted (D4 again), unless the neutrino's mass is tied to m_ν by the seesaw, which may give one number: M_N. That number is the result to look for. | — | numerical |
| B3 | Does any λ_s other than 0.1 let a single resident meet F2? | No: β_λ(M_Pl) at the F1 point is set mainly by λ(M_Pl) = 0 and the gauge and top terms; the portal adds a positive term, so it moves the wrong way. | B2 | numerical |
| B4 | Hand B1 to B3 to DESSERT as a proposed study, with gates written first. | A plan file there; no result claimed here. | B1, B3 | record |
| R | Review round 17; tag v0.2.0. | — | A5, B4 | release |

**A1 done (2026-12-08):** half forced, see L8 and review round 17. A2 to A4 go on with d as a free parameter.

**A4 done (2026-12-08):** free fall beats clocks by 4·10⁵ in Model B (L9), not the three orders expected; A3 (atom interferometer) is still open and now matters less.

**B2 and B3 done (2026-12-08):** L10 (no λ_s helps one resident) and L11 (singlet plus one seesaw neutrino: y_N = 0.27 ± 0.01); B4, the proposal to DESSERT, can now be written. A2 and A3 are open.

**A2 and A3 done (2026-12-08):** L12 (Newtonian limit; Newton–Cartan with a connection per species) and L13 (atom interferometers 8·10⁵ weaker than MICROSCOPE). Left: A5, the hypothesis map, and B4, the proposal to DESSERT.

**A5 done (2026-12-08):** the hypothesis map (figure in the chapter and the README), with slots filled as they stand: O5 and N7 to N11 are still the author's. Left: B4 (proposal to DESSERT), then the tag.

**B1 done, B4 written (2026-12-08).** B1: L14, F2 is the vanishing of the quartic's share of the trace anomaly; it does not follow from the principle. B4, the proposal for DESSERT, to be offered to the owner of that repository under its own rules (sealed gates first):

> **Proposed study P13: the singlet with a vacuum value together with one seesaw neutrino.** Question: do F1 and F2 hold together for the pair, and what does it predict? *Written before running:* yes, at y_N between 0.25 and 0.29 (objectivity L11 found 0.273 at λ_s = 0.1 and 0.260 at λ_s = 0.03), M_N = y_N²v²/(2m_ν) between 4·10¹³ and 5·10¹³ GeV at 0.05 eV. *Gates:* P2's instrument gates (six) pass; the run reproduces P9's +6.96·10⁻⁵ for the singlet alone before the neutrino is added. *Inputs fixed before the run:* m_t = 172.60 GeV, λ_s ∈ {0.03, 0.1, 0.3}, M_S ∈ {10⁴, 10⁹, 10¹⁶} GeV, m_ν = 0.05 and 0.01 eV. *Decision rule:* a solution with M_N above 7.5·10¹³ GeV (N = 1) is reported as outside P3's budget even though the singlet compensates it. *What it does not show:* whether either particle exists.

**III3 done (2026-12-08):** the coupling scale must exceed 9·10⁵ M_Pl if tied to the Planck mass (L15); with the charges kept at one this is the answer, and the leaf now reads "state the choice with its price".

**II3, homogeneous case done (2026-12-08):** L16. Static Schwarzschild with ε ≠ 0 and the later leaves remain.

**VI3 done as literature (2026-12-08):** see theory-space.md section 6c. Open: reading the named reviews in full.

**I1 done as a table (2026-12-08):** theory-space.md section 6d; a formal independence proof (I2) and an extended consistency check (I3) are open.

**Progress bar (2026-12-08):** drawn from docs/progress.json on every build (tools/figures.py, figure thesis-progress), shown in the README. Move a leaf in that file when its branch is merged.

**The critical path:** A1 → A3 → A4 → A5 → R. B runs alongside it. The first step to take is A1: it turns the assumption behind the whole map (Model B) into a derivation, or shows that it is not one.

## Done 2026-12-08: the space of theories (extends the ladder below)

The ladder became one path through a hypercube (1/c, G, ħ, ε): chapter [theory-space.md](#ch-theory-space), propositions L1 to L6, three figures. Still open from the ladder: the hypothesis map (step 4) and time across the ladder against clock precision (step 5); a tag v0.2.0 after both.

## Next (prepared 2026-12-08): the ladder of correspondences

**The question (the author's, 2026-12-08).** Is the relation between Einstein and objectivity one step of a chain, like Newton and Einstein? Are there four theories, is one missing, and can time be carried freely between all of them?

**The working hypothesis, stated before any computation.** The chain has four levels, and the one that is easy to miss is special relativity, between Newton and general relativity. Each level removes one absolute structure. In the language of Anderson and Friedman, already used for F1 to F3:

| Level | What is still absolute | What becomes a field or a choice | Correspondence limit back to the level below | Time at this level |
|----------|-------------------|---------------------|----------------------|----------------------------|
| 1 Newton | space, time, simultaneity | — | — | absolute t |
| 2 Special relativity | the flat metric (Minkowski) | simultaneity | v/c → 0 | proper time τ along a worldline; t depends on the frame |
| 3 General relativity | G, Λ and the mass ratios | the metric | curvature → 0 locally (Gm/rc² → 0) | τ, which also depends on the potential |
| 4 Objectivity | only the causal class | the scale ratios v/M_Pl, Λ_QCD/M_Pl (and Λ in the global O5) | the ratios frozen (E7) | the count of Compton ticks, Φ = ∫(−T) d⁴x / ħ: a pure number |
| 5 ? | nothing | the causal order itself | causal order definite (a classical limit) | open |

A fifth level would drop the last absolute structure, the causal class. Quantum superpositions of causal order (indefinite causal order) are a known candidate. Nothing in this repository says it exists; it is the place where the selection rule "no absolute structure except the causal class" would itself be relaxed.

**Time transfer (hypothesis T).** A reading of time can be carried down the whole ladder without loss as a pure number of ticks. At each level it is the limit of the reading one level up: Φ = mc²τ/ħ in levels 2 to 4, and τ → t as v/c → 0 and Gm/rc² → 0. Two places break the transfer, and both are already proved locally: matter with T = 0 carries no ticks (P3), and two kinds of matter disagree on their ticks if v/Λ_QCD varies (O6, S2). So time is "freely transferable" exactly where scale is broken, and the same for every kind of matter.

**Steps (each a branch; expected outcome written before computing):**

1. **Literature, described.** Anderson 1967 and Friedman 1983 on absolute structure (Giulini 2007 already read); textbook correspondence limits (SR → Newton, GR → SR); indefinite causal order (Oreshkov, Costa and Brukner 2012; the quantum switch). Expected: the four-level ladder is known in pieces, with no single source putting objectivity on it; level 5 is discussed in quantum gravity, not as a step of this ladder.
2. **Proofs, a new group L (the ladder).** L1: τ = t√(1 − v²/c²) → t as c → ∞ (sympy series). L2: the weak-field clock rate 1 + Φ/c² → 1 as G → 0, and the metric → Minkowski. L3: E7 restated as the step from level 4 to level 3. L4: the tick count Φ = mc²τ/ħ is invariant under a change of units (E1) at every level, and reduces level by level. L5: the two failures of transfer (P3, S2), stated as conditions. Expected: L1 to L4 hold exactly; L5 is a restatement, labelled so.
3. **Figure 1, the ladder** (the map the author asked for): five columns, Newton → SR → GR → Objectivity → ?, each with its absolute structure and its time, arrows labelled with the correspondence limits, level 5 drawn dashed.
4. **Figure 2, the hypothesis map:** O1 to O6, C5 or O5, T and the ladder as nodes, dependencies as edges, coloured by standing (proved, conditional, open, the author's choice).
5. **Figure 3, time across the ladder:** the fractional rate difference of two clocks, by level, against what is measured. Newton gives zero; SR gives v²/2c²; GR adds ΔΦ/c²; objectivity adds (f_A − f_B) Δln(v/Λ_QCD), bounded by N2 and N5. Plotted with the precision of today's clocks. Every number is computed in `proofs/`.
6. **A chapter, `docs/ladder.md`**, placed after the correspondence. It holds the table above, hypothesis T, the three figures, and the conclusions, each with its standing.
7. **README.** A section "The ladder", with Figures 1 and 2 and five conclusions at most, each with its Id and standing. Then a review round, and a tag v0.2.0.

**Conclusions expected (to be checked, not yet results).** (a) Objectivity is the fourth step of a known pattern, each step trading one absolute structure for one observable. (b) The observable of each step vanishes exactly in its correspondence limit: v/c for SR, Gm/rc² for GR, f_A − f_B for objectivity. (c) Time can be carried losslessly through all four levels as a pure number of ticks, except where T = 0 or O6 ≠ 0. (d) A fifth step would have to relax the causal class; this theory does not say whether one exists.

## Next (prepared 2026-12-07, after v0.1.0)

Each step is a branch; the release pipeline publishes whatever passes. Two decisions are the author's and come first.

1. **Two decisions for the author.** (a) The form of O5 ([decision-o5.md](#ch-decision-o5)). (b) Whether the theory states that the shift of v/Λ_QCD since recombination is below about 2 × 10⁻⁶ unless a hidden sector decays the field (N7 to N11). **Corrected 2026-12-16 (SIRA M179):** the statement holds for a coupling linear in the field; for a quadratic coupling N12 allows a shift of 10⁻² at recombination past the clock and quasar bounds, with no decay, for m between 9·10⁻³⁰ and 5·10⁻²⁹ eV (the equivalence-principle bound is not yet shown to hold, SIRA M187), so the proposal should say "linear coupling". Nothing below waits on them. *Noted (2026-12-25): computed since (row N12 of [theory.md](#ch-theory), third note): C of at least about 0.7 to 1.2, free fall is passed only for part of the unknown phases, and the shift at nucleosynthesis is larger than at recombination.*
2. **Read N6's inputs in full.** *Zhang et al. read in the text (2026-12-07): the ratio stands; its systematic uncertainty is not yet given ("will be explored in future studies"), as expected. Lange et al. checked on the arXiv page: "1.0(1.1)×10⁻¹⁸/yr" for α, as used; the same sentence gives −8(36) × 10⁻¹⁸/yr for the proton-to-electron mass ratio.* Zhang et al. 2024 (arXiv:2406.18719) and Lange et al. 2021 (arXiv:2010.06620) are used from abstracts and search summaries. Expected outcome, written before reading: the numbers stand; the Th/Sr ratio's systematic budget may differ from its statistical one.
   *Follow-up 2026-12-16 (SIRA B108, corrected the same day): a first repeat exists. Ooi et al. 2025 and 2026 give a standard error of 280 Hz on the mean over four months (and 220 Hz over seven) with no drift seen. That is not a drift bound. A trend estimate gives about 2.4 × 10⁻¹⁶ per year (1.1 × 10⁻¹⁶), 2.9 and 1.3 times weaker than N5 (with N5 as corrected on 2026-12-25, 1.04 × 10⁻¹⁶: 2.3 and about 1.1 times). Next: a linear fit of the published ν(t), and α in the same comparison.*
   *Open question 2026-12-16 (SIRA B110): L8 leaves the amplitude of the trace coupling free, d = 2/α² if M_\* = αM_Pl. N4's universal coupling is the Damour–Donoghue gluon coupling d_g* (bridges.md), not obviously the same object. A mapping between the two would turn the bound of N4 into a bound on α; none is derived, so no number follows.* **Sharpened 2026-12-16 (SIRA S128, own reading of arXiv:1007.2792 eqs. 18, 26, 27 and section 3.3).** In Damour and Donoghue's parametrisation the dimensionless ratios m_i/Λ_QCD move with φ only through d_mi − d_g, and a pure coupling to the trace is d_mi = d_g: it rescales every mass by one factor (the theory's S1) and leaves ln(v/Λ) unchanged at linear order. So the quantity that N2, N3, N5 and N6 bound is the non-universal part (d_h − d_g), not L8's trace coupling. L15 turns the MICROSCOPE bound on the variation of ln(v/Λ) per unit potential into M_\* > 9·10⁵ M_Pl by setting that variation equal to d = 2M_Pl²/M_\*² ("unit charges"), which amounts to d_g = 0 and d_h = d, a Higgs-only coupling and not a trace coupling. Question for the author: what does L15 mean by "unit charges", and does the bound belong to the Higgs-only case? The coefficient d = f(d_g*) (a guess consistent with the structure: 2 d_g*²) is not derived; SIRA node S166. Not yet a change to any row.
   *2026-12-25: the K_α behind the recorded K_q = −1.19 × 10⁴ has since been revised (arXiv:2407.17300, 2611.21807); the sign and size of K_q are not established (see N6).*
3. **An inflaton that starts potential-dominated** (the last open case of H10). *Done as H13 (2026-12-07): the expectation holds.* Expected outcome: going back from the turnaround, kinetic domination at the bang is generic, so the sign change of H10 survives unless the bang is replaced (a no-boundary start would remove the divergence at the bang and leave only the crunch's).
4. **The quantum edge beyond E6b.** *The torus half done as E6c (2026-12-07): isolation, not stationarity, is E6's condition; P3 agrees. The relativistic bound state done as E6d (Dirac hydrogen, ground state): the expectation holds.* A relativistic bound state, or a field in a box, with the stress integral computed. Expected outcome: von Laue's condition holds for any stationary, isolated system with finite stress, and fails on a torus (no isolation), where radiation reads no mass, as P3 already says.
4b. **Light, the rate field and gravity (2026-12-16, E8 to E10).** Expected outcome, written before the derivation (SIRA research/traces/LEAD.md, node L83): light reads only the optical geometry; a universal scale share f gives γ = 1 − 2f, bounded by Cassini near 10⁻⁵. *Done: E8, E8b (f ≤ 1.25 × 10⁻⁵ at 2σ, which bounds the universal part of a field coupled to T as in A1's Model B), E9 (N-03 and N-04 of the Middle Ground intake: the rate inside matter follows from P and ε, the vacuum part only from geometry) and E10 (E6 with gravity: the clock of a self-gravitating body reads Mc² − 6∫PN dV; E6's step assumes no force density, which is the virial). The prediction held. Pointed out from SIRA (A72) and confirmed by an outside reading on 2026-12-16. E11 added the same day (prediction in SIRA node L90 before the proof): in flat FRW light sees no expansion and 1 + z is a ratio of matter scales; held. E8c (prediction in SIRA node L92): space keeps the optical geometry, which fixes the causal order and is curved by matter at 32π(1 − f)Gρ/c²; held, with one factor of 2 corrected in an assert while writing. E8d (SIRA node L93): the strong-field optical geometry; photon sphere from h alone, ISCO needs N; held. E9b (SIRA node L96): in a cold star μN is constant (Klein 1949), the clock rate is the inverse energy per particle; held.*
5. **R11.** *Done (2026-12-07): their group's 2017 paper requires compact sections; H5 and H6 add that k > 0 is needed for ordinary fluids, whatever the topology.*
6. **The pipeline.** Measured on run 47911399307: the whole build takes about 2.5 minutes, of which installing TeX takes 87 s and the PDF 3 s. Most of the waiting seen on 2026-12-07 was the queue of pushes, not the build. Low priority; a cache of the TeX packages would save about a minute.


The next iteration, in order. Each step is a branch.

1. **R12, the author's choice.** *Done as [decision-o5.md](#ch-decision-o5) (2026-12-07): the page is written and the decision waits on the author.* Present the fork of C5 as a one-page decision: global (refutable: closed space, a collapse, a bound on Λ_res) against local (a cancellation without a prediction). Nothing below depends on the answer, except that 3 matters only for the global form.
2. **O6 as the theory's experiment.** *The table is in the README under "What the proofs change" (2026-12-07). Done as N6 (2026-12-07): the expectation holds; the nuclear clock passes N5 after a repeat about 3 years later at the 2024 precision, and by a factor of 38 at 10⁻¹⁵, where α becomes the limit. (With N5 as corrected on 2026-12-25: about 2.4 years and a factor of 47; both rest on the superseded K_q and K_α, see N6.)* Write the falsifier as one table with next-generation numbers. With fixed Yukawa couplings, m_q/Λ_QCD ∝ v/Λ_QCD, so a clock sensitive to m_q/Λ_QCD measures our number directly. Found by one search on 2026-12-07, not yet read: the ²²⁹Th nuclear clock's enhancement for α is K ≈ −0.82 × 10⁴ (Fadeev, Berengut, Flambaum 2020, arXiv:2007.00408) or 5900(2300) (Beeks et al., arXiv:2407.17300). Its sensitivity to m_q/Λ_QCD is predicted to be enhanced (Flambaum), but no number was found. Read on 2026-12-07 (HTML v2, body): Caputo, Gazit, Hammer, Kopp, Paz, Perez and Springmann, arXiv:2407.17526, Phys. Rev. C 112, L031302 (2025). They give K_em ≳ 10⁴ (halo model) and, for the strong coupling, K_s ~ β K_em with β of order one (their eq. 4). They give **no coefficient for m_q/Λ_QCD**, and they state that the nuclear model is the main uncertainty. So the expectation below is not yet supported. A change of α_s at a fixed high scale moves Λ_QCD, so K_s bears on Λ_QCD/M_Pl rather than on v/Λ_QCD directly. Next to read: Flambaum's papers that give the X_q = m_q/Λ_QCD coefficient. One search found two values, from search summaries only and not yet read: K_q ≈ 1.5 × 10⁵ (Flambaum and Wiringa 2008, arXiv:0807.4943, computed before the transition energy was revised to about 8 eV) and K_q ≈ 10⁴ (Fadeev, Berengut and Flambaum 2021, arXiv:2112.13195, with δf/f = K_q δm_q/m_q). With fixed Yukawa couplings, δ ln X_q = δ ln(v/Λ_QCD), so K_q is the coefficient O6 needs. **Read on 2026-12-07** (HTML v1, in full): Fadeev, Berengut and Flambaum, arXiv:2112.13195 (DOI 10.1103/PhysRevC.105.L051303, not opened). Their eq. (5) is δf/f = K_q δm_q/m_q with m_q measured in units of Λ_QCD, i.e. K_q is the coefficient of δ ln X_q. Table 1, ²²⁹Th 8 eV: K_q = −1.19 × 10⁴ (13 % experimental; about 25 % from the constant-density ansatz). So at equal fractional precision a ²²⁹Th clock bounds d ln(v/Λ_QCD)/dt about 10⁴ times more tightly than an atomic clock with K of order one. The bound itself depends on the drift a ²²⁹Th clock comparison achieves, which is not assumed here. The α term (K_α = −0.82 × 10⁴) enters the same frequency, so a ²²⁹Th result constrains the combination K_α δ ln α + K_q δ ln X_q. Separating the two needs a second clock. Expected outcome, written before reading (kept as written): the nuclear clock's sensitivity to v/Λ_QCD is enhanced by a large factor, as for α, so its bound on d ln(v/Λ)/dt could pass N5's 8.4 × 10⁻¹⁷ per year. The bound for MICROSCOPE's successors is to be looked up, not assumed.
3. **The singular ends from physics.** *Done for one model as H12 (2026-12-07): an effective bounce is a cutoff at 4ρ_c, and the bound of H11 survives.* Open: an asymptotically safe end; whether a single-cycle bounce is natural.
4. **A dynamics of v/Λ_QCD** priced by N4. *First case done as N7 (2026-12-07): a free massive field is excluded as the carrier of any shift since recombination above about 2 × 10⁻⁶. Second case done as N8: linear damping (Hubble friction or the Damour–Nordtvedt attractor) does not stop a field fast enough to allow a shift of 10⁻² (it needs p ≥ 1.29 at ω₀ = H₀). The expectation, that N4's tuned coupling would be the price, was incomplete: the price is also a dissipation channel. Third case done as N9: a decaying field is allowed if its lifetime lies between about 0.37 Myr and 0.8 Gyr. Fourth case done as N10: the products are allowed if d > 0.026, and then N4 asks for a cancellation to about 4 × 10⁻⁸. N11: a field decaying through gravity falls short by about 100 orders of magnitude. **Proposed to the author:** the theory should state that the shift of v/Λ_QCD since recombination is below about 2 × 10⁻⁶, unless a hidden sector supplies the decay. That makes a percent-level CMB shift a test of the theory, not a tunable effect.* **Corrected 2026-12-16 (SIRA M179, row N12):** this holds for a linear coupling only; a coupling quadratic in the field (the axi-Higgs model, Fung et al. 2021) falls as a⁻³, oscillates at 2m and passes N5 and the quasar bound for m between 9·10⁻³⁰ and 5·10⁻²⁹ eV, with no decay (not yet shown to pass the equivalence-principle bound; V185). *Noted (2026-12-25): for a linear, long-range, unscreened field this window is closed by free fall toward the Sun (notes at N4 and N10 in [theory.md](#ch-theory)).*


0. **The fork of C5 is the first open choice of the theory.** Proposed to the owner, not adopted: "O5 is taken in its global form (ΔΛ = 0)". That makes the theory refutable by a measured k ≤ 0 or by a dark energy still constant at the turnaround. The local form makes O5 a cancellation without a prediction.
- **From the translation:** (a) horizons: done as E5, E5b, E5c (the lifetime in ticks, any emission law, the lifetime as entropy squared); still open, the microscopic origin of the entropy and the interior; (b) done as E1c; (c) the frame equivalence behind E2 is Dicke 1962 (Faraoni and Nadeau 2007, sections 1, 3.1 and the start of 3.2 read); the rest of that paper is not read.

1. **Which average.** *Done as C6 (2026-12-07). The expectation is half right. The 4-volume average is objective, as expected. The cell-wise mean is not, unless the cells are weighted by their 4-volumes, and then it is the same average. So the principle does decide: the averaging is fixed. What remains is physics: which history, homogeneous or inhomogeneous, and whether the constraint is global or per cell.* The sign of the residual Λ depends on whether ⟨T⟩ is taken over the homogeneous background (negative: Avelino; our C3) or over isolated collapsing cells (positive Ω_Λ = 0.704: Lombriser). Test both against the principle: is the cell partition a change of description (then it may not matter, and the two must agree) or a physical structure (then the principle has to say which is objective)? Expected outcome, written before the work: the 4-volume average of a scalar is invariant under all five changes; the cell-wise one is too, provided the cells are defined by the dynamics (bound or not), so the principle does not decide, and the choice is physics, not description.
2. **A transient dark energy in H3.** The curvature comparison is done as H8, under an assumption about the transient. The obvious candidate, KP 2014's linear quintessence, is disfavoured in the global version (H9, corrected). Avelino 2014 (sec. III.B, read) shows that its kinetic energy grows as a⁻⁶ towards the crunch, w → 1, and Λ becomes infinite without a cutoff (with KP's Planck cutoff, large: H9). Next: which transients avoid kinetic domination at the crunch fast enough to keep ⟨T⟩ finite. A scalar whose kinetic energy dominates at the crunch makes ⟨ρa³⟩ diverge like ∫dt/t. A candidate allowed class is a transient that decays into dust or radiation before the turnaround. Add a component with w > 1/3 near turnaround (Avelino: Λ > 0 there) or a quintessence, and ask what fraction is needed for today's acceleration. Then compare the curvature with Planck 2018 with BAO, Ω_K = 0.0007 ± 0.0019 (1σ, as quoted in secondary sources; read the Planck paper itself before use).
3. **Done (2026-12-07): Lombriser's framework sits on the free side of the C5 fork.** D'Amico et al. 2017 (their eqs. 15, 16) show that a theory whose Λ counterterm is an integration constant must be retuned at every loop order. Lombriser (2019, read in full) states that the one-loop residual of his eq. (7) has "no guarantee" of radiative stability. To fix that he adds a classical counterterm, his eq. (8), and is left with "a free classical cosmological constant that is radiatively stable and determined by measurement". That is the analogue of ΔΛ. So his positive cell-wise Λ belongs to the branch where Λ is not predicted. Under the global choice (ΔΛ = 0), the sign of the residual Λ stays negative for ordinary matter (C3, H7).
4. **Prior art still unread** (KP 2014, arXiv:1406.0711, now read in full: it holds the sign rule w ≷ 1/3 and the need for compact space; H5 contradicts its k ≤ 0 existence sentence): Kaloper, Padilla, Stefanyszyn and Zahariade 2016 (arXiv:1505.01492), Kaloper, Padilla and Stefanyszyn 2016 (arXiv:1604.04000). Needed before G3 and the Compton-phase reading of C3 may be called ours.
5. **H10 widened**: done in mass (m = 0.3 to 10: only a light field makes the residual positive) and in the cutoff (H11: a cutoff-independent bound). The bang is already inside H10, whose history is integrated backwards to the bang with kinetic domination there too. Quartic and exponential (λ = 1) done, both tested. A second initial state (φ₀ = 0.6) done, tested. Still open: an inflaton that starts potential-dominated, as Kaloper and Padilla assume.
6. **A dynamics of v/Λ_QCD** priced by N4, the one remaining demand of the selection rule (G3). *Noted (2026-12-25): for a linear, long-range, unscreened field N4's price cannot be paid (note at N4 in [theory.md](#ch-theory)).*

## Next: bridges still missing

Each is a reading first, then a re-derivation. None needs a new instrument.

| # | Bridge | From | To (established) | First step | Decides |
|---------|----------------|---------|------------------|----------------------------------------|---------------------|
| ~~2~~ | ~~Numbers for the core~~ (done) | S2, S3 | equivalence-principle and clock bounds | read Damour and Donoghue 2010 and Uzan 2011 in full; write f_X for titanium, platinum, and for the clock pairs actually compared; put the MICROSCOPE bound and the clock bounds into S2 and S3 | a numerical bound on the variation and the gradient of v/Λ_QCD. The same table closes mass-confusion's first iteration (Q-0002 with Q-0007) |
| ~~3~~ | ~~Fixed against dynamical structure~~ (done, F1 to F3) | point (b) of BRIDGES.md | general covariance and background independence (Giulini 2007 in full; Anderson's absolute objects) | list every structure the theory uses and mark it fixed or dynamical; state "no scale is fixed" as a condition on that list | whether the principle has content, and what form its own derivations must take |
| ~~4~~ | ~~The trace beyond classical fields~~ (done at one loop, A1 to A3) | T2, B6, B7 | the trace anomaly (the trace contains the β-functions) | read one textbook derivation; re-derive for QCD at one loop that the trace of the gluon field is proportional to β(g) F²; connect to Λ of B6 | the quantum half of O3, and time-matters D3-015 for fields |
| ~~5~~ | ~~Duration as accumulated scale breaking~~ (done for classical point matter, P1 to P3) | O2, T1, B4 | proper time of a massive particle; the Compton clock | for a gas of free particles show that the integral of −T along the flow counts Compton ticks, including pressure; find where it fails | whether O2 is a theorem, a definition, or false |
| ~~6~~ | ~~The closure premise~~ (done, C1 to C4) | T4 | vacuum energy sequestering (Kaloper and Padilla 2014 in full) | find what ⟨R⟩ = 0 follows from there and whether the averages exist in a universe that expands for ever | whether O5 stays a postulate |

## The iteration that was prepared for bridge 3 (kept; done as step 5)

**Bridge 3: fixed against dynamical structure.** Of the bridges, only this one decides whether the principle has content (BRIDGES.md, section 2(b)); bridges 2, 4 and 5 gave the core numbers and proofs it will rest on.

1. **Read first.** Giulini 2007 (arXiv:gr-qc/0603087) in full; Anderson's absolute objects (to be located); Pitts on "absolute objects and counterexamples" (to be located). Record each with its reading level.
2. **Inventory.** Every structure the theory uses, marked fixed or dynamical: the metric (dynamical), its conformal class (dynamical), the unit of mass (fixed? — the claim is no), the renormalisation scale μ (a choice), Λ_QCD and v (dynamical if a field like φ of N1 exists; fixed in the Standard Model), the order of records (dynamical), M_Pl (fixed: the one scale left).
3. **Expected outcome, written before the work.** In the Standard Model with general relativity, exactly one dimensionful constant is fixed, M_Pl, and every ratio m/M_Pl is a fixed dimensionless number; "no scale is fixed" then has content only as the statement that these ratios are values of fields. If that is what the inventory shows, the principle's content is O6 itself (N2 to N5) and the theory's own derivations must start from a dynamics of v/Λ and v/M_Pl. If the inventory finds a second fixed scale, the five changes of description are not all admissible and the principle must name which.
4. **Proposition to prove.** A statement of the form "a structure is objective iff it is invariant under the five changes and is not an absolute object", checked on the examples B1 to B7.

**Then bridge 6 (the closure premise ⟨R⟩ = 0)**, which waits on Kaloper and Padilla 2014 read in full.

| If bridge 3 finds | Then |
|-----------------------|-----------------------------------------------------------------------------|
| one fixed scale, M_Pl | derive: the dynamics of v/Λ consistent with N4's tuning, as the first result of our own (*noted 2026-12-25: excluded for a linear, long-range, unscreened field, see N4*) |
| a second fixed scale | restate the principle with a named exception, then return to the derivations |
| no workable definition of absolute object | the principle stays a heuristic; the theory is O6 plus O2 plus O3, which are proved |

## Then: derivations of our own

These wait for the bridges, because each needs one of them as its ground.

| Derivation | Needs | What would make it a result |
|---------------------------------------|---------------|----------------------------------------------|
| A refutable statement of the theory: the allowed window for a non-universal scale breaking, epoch by epoch | bridge 2 (done: the window is N5's table) | **next**: write it as the theory's falsifier in the README; a scale shift seen in free fall above 2.5 × 10⁻¹² per unit potential, or a recombination shift without the switch-off, ends O6 as stated |
| "No scale is fixed" as a selection rule on field content | bridge 3, bridge 4 | it excludes something that is otherwise allowed |
| A third condition beside F1 and F2 (D4 shows two are not enough) | bridge 4, DESSERT's validated instrument | a prediction sealed before the measurement |
| Common time as rank one, with its breaking computed from field content | S4, bridge 2 | the size of the rank-two part for known matter |

## The fork after bridge 2

| If | Then | Why |
|-----------------------------------------|----------------------|-------------------------------------|
| the bounds leave a window for a varying v/Λ_QCD | derive the refutable statement first | it is the only place the theory touches a measurement |
| the bounds close every window | bridge 3 next | the theory then has content only as a statement about structure, and that must be settled |
| Damour and Donoghue show the two-origin model is too crude (a third origin of mass matters: electromagnetic or quark-mass terms) | extend `proofs/scale.py` to n origins before anything else | S2's "one number" becomes n − 1 numbers |

## Rules of a step

Read first; write the expected outcome before computing; a proposition is a function that fails when the statement is false; novelty is `known` unless a described search says otherwise; what failed is kept.

## Update 2026-12-16 (SIRA wave 10: K173, S166, M179, M180, R178)

- **N8 corrected, N12 added.** The conclusion that a shift of 10⁻² needs a decay holds for a linear coupling only. A quadratic coupling (`proofs/quadratic_field.py`, 16 tests; the model is the axi-Higgs model of Fung et al. 2021 and Luu 2022) passes the clock drift bound (N5) and the quasar bound for m between 9·10⁻³⁰ and 5·10⁻²⁹ eV, with C ≥ 0.25, and needs no decay. The onset factor of a free field is 3/2 (QF6), not a free parameter: the first version of this paragraph gave 4·10⁻³⁰ to 10⁻²⁸ eV from the sudden-switch range ξ = 1 to 3, which the independent review SIRA V185 (F1) corrected. **Not shown:** that the field passes the equivalence-principle bound (the reviewer's estimate puts it 3 to 6 times over, uncertain by a factor of a few; SIRA M187), so "passes all tests" is not claimed. N9 to N11 hold for a linear coupling. *Noted (2026-12-25): computed since (row N12 of [theory.md](#ch-theory), third note): C of at least about 0.7 to 1.2, free fall is passed only for part of the unknown phases, and the shift at nucleosynthesis is larger than at recombination.*
- **L15 depends on the source charge (S166).** M_\* > 9·10⁵ M_Pl holds for unit source charge; for a consistent Higgs-only coupling it is 2.5·10⁵, and a pure trace coupling is bounded only through γ (M_\* ≥ 400 M_Pl). Which coupling the theory means is the author's reading (open).
- **Electron or Higgs (M180).** A frozen quadratic field gives the same shift at BBN and at recombination. The BBN window for v (−0.48 to +0.86 %) and the recombination fits for m_e (+0.6 to +1.2 %) differ by 0.5 to 1.1σ; the comparison with the DESI likelihood inside the BBN code has not been made. The ²²⁹Th/⁸⁷Sr ratio responds with K_q = −1.19·10⁴ to a vev field and with no enhancement to an electron-only field; the window predicts a ratio drift of 1.4·10⁻¹³ to 10⁻¹² per year, 3.9 to 27 times below the Ooi trend bound (own reading of a figure, SIRA B109); about 12 to 17 months of that series would reach the window top (own estimate; the 10-month series of arXiv:2602.16804 gives a 2σ trend bound 1.4 to 2.3 times above it, SIRA R186). *Noted 2026-12-25: the upper end 10⁻¹² and the ratio 3.9 used the old clock bound; with 1.04 × 10⁻¹⁶ they are 1.2·10⁻¹² and 3.2. The lower end does not depend on the clock bound: 1.4·10⁻¹³ (ratio 27) is the sudden switch ξ = 1; the free field ξ = 3/2 gives 2.2·10⁻¹³ (ratio 18). The months and the 1.4 to 2.3 used the old top and were not recomputed; a higher top needs fewer months.* *Noted (2026-12-25): the shift at nucleosynthesis is not the same as at recombination; electron-positron annihilation moves the field (note at N12 in [theory.md](#ch-theory)).*
- **The global form against the crossing (K173).** The data do not require w to cross −1 at 3σ, but non-parametric reconstructions also cross near z ≈ 0.5. The flat non-crossing fits are 4 to 15 in χ² behind CPL; a varying electron mass closes most of the thawing gap (Smith et al. 2025); the curved thawing fits that match CPL appear to use open curvature, the sign the global form forbids (Figure 5 of Dinda and Maartens gives a positive initial curvature, which converts to Ω_K0 ≈ +3.4·10⁻³, open, about 2σ: our conversion, SIRA D184). Details: [`decision-o5.md`](#ch-decision-o5).
- **Open:** the large fit with a varying electron mass (SIRA M181) needs a Boltzmann code with a mass switch; read arXiv:2602.16804 and the Nature version of Ooi et al. first; the author's K0 (global or local O5) and the reading of L15.


- **Closed-space fit (SIRA K177, [closed-fit.md](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b/docs/closed-fit.md), `analysis/closed_fit.py`, 15 tests).** With Ω_K ≤ 0 every closed fit sits at the boundary Ω_K = 0 (closed equals flat); freed, Ω_K goes open (about +1 to +2.4·10⁻³) in 11 of 12 fits. The cost of the minimal global form (step-down) against CPL is 3.6, 4.2, 4.8 with the repository's flat CMB block, but 0.5, 1.2, 1.1 with the curved block of Chen, Huang and Wang (Table 1, "ΛCDM + Ω_k"); the registered prediction (cost ≥ 3 on all samples) held in the first and failed in the second, so the verdict depends on the CMB prior, and a full curved CMB likelihood is needed to settle it. Not done: the last Λ_res rows, a scalar-field thawing fit (CPL with w ≥ −1 was used).


# Review {#ch-review}

A self-review of the repository, written so that a reader can see what was checked and what was found. Each finding has a state. Findings are never deleted; a fixed one stays, marked fixed.

## Round 1 (2026-12-07)

Scope: README.md, BRIDGES.md, PLAN.md, TRANSLATION.md and every proposition in `proofs/` against its row. Method: read each statement against the code that proves it and against the other statements; run the suite.

### Coherence

| # | Finding | Severity | State |
|---------|---------------------------------------------------------------------------------|---------|----------|
| R1 | README gave the test count as 43; the suite has more. The count edits after 43 had silently not applied. | wrong number | fixed: the count is now stated by the suite itself (see README) |
| R2 | The README table lacked H2 (the cycloid) and N3 (the spatial gradients), which the code proves. | omission | fixed |
| R3 | "What the proofs change", the closure paragraph, said the sign of Λ depends only on the averaging (Avelino against Lombriser). After C5 and H10 the sign also depends on the matter content (fluids against a rolling scalar) and on the cutoff. Lombriser's positive value lies in the ΔΛ-free branch. | contradiction between sections | fixed |
| R4 | "What is not proved", H8's assumption, listed the options left for the transient and still implied that a scalar was out. H10 allows it. | contradiction | fixed |
| R5 | The Layout section listed `selfconsistency.py` as H1 to H3 and `closure.py` as C1 to C4. They now hold H1 to H10 and C1 to C5, and `translation.py` was missing. | stale | fixed |
| R6 | `drafts/` was described as "not filed"; the four drafts were filed as time-matters issues #34 to #37. | stale | fixed |
| R7 | H9 was first stated as an exclusion, then as "disfavoured", then withdrawn by H10, all on one day. All three wordings are kept in git history and marked in BRIDGES.md. The lesson: the cutoff that Kaloper and Padilla state was not read before the claim was made. | process | recorded; rule added below |
| R8 | H3 and C4 were first labelled "ours" and later found in Avelino 2014 and Lombriser 2019. | novelty claimed before the search | fixed at the time; rule below |

### Content

| # | Finding | Severity | State |
|---------|-----------------------------------------------------------------|---------|-----------------------------|
| R9 | E3 (proper time = phase × ħ/(mc²)) is an identity, not a theorem; its content is P1. | labelling | TRANSLATION.md marks it as identity |
| R10 | H10 uses one potential (m²φ²/2) and, at first, one light mass (since widened to m = 0.3 to 10: the sign turns negative for heavy fields; the m = 10 value is rough; and to a quartic potential, same pattern, now a test). The analytic tail assumes kination continues to the cutoff; that was checked at a density of 10¹⁰ (kinetic fraction above 0.9997) but not beyond. | limited scope | partly fixed: the tail predicted from 10¹⁰ matches direct integration to 10¹⁶ within 6 × 10⁻⁵ (a test); the exponential potential and a second initial state added (tests). An inflaton that is potential-dominated at the start remains open |
| R11 | H5 contradicts a sentence of Kaloper and Padilla 2014. One web search and one later paper (D'Amico et al. 2017) were read; KP's own later replies were not. | claim against the literature | open |
| R12 | O5's form (global or local) is a choice the author has not made. Many results (H1 to H10) hold only in the global form. The README says so in the O5 row and in "What is not proved". | dependence on an open choice | stated; decision belongs to the author |
| R16 | E2 first said a universal scale variation "is a change of description". Only the matter action is invariant; the gravitational action is not invariant under a local Ω(x), so the full statement is the Jordan–Einstein frame equivalence of a scalar-tensor theory. | overstatement | fixed in E2's docstring, README and TRANSLATION.md; the frame equivalence is marked imported |
| R15 | E1 was first proved for the Friedmann equation only, which is not "universal". | scope | fixed: E1b proves the field-equation statement for a general diagonal 4-metric; a fully general metric is now covered by E1c (Christoffel symbols are invariant) |
| R13 | The principle's "five changes" are not independent: B7 shows that changes 2 and 5 are one change once a regulator exists. The README still lists five. | presentation | fixed: README keeps five and says under the table that 2 and 5 coincide once a regulator is present |
| R14 | Singularities: several results (H7, H9, H10) depend on a cutoff. The principle itself (change 5) says such results are not objective until the cutoff is replaced by physics. TRANSLATION.md section 4 now states this as the theory's own edge. | edge of validity | stated |

### Rules added by this review

- Read every limit, cutoff or regularisation the source states before claiming an exclusion (from R7).
- Search for prior art before writing "ours", not after (from R8; the rule already in the README is "nothing is called new without a described search", and it was broken twice).

## Round 2 (2026-12-07)

- Added an automatic check, `test_every_readme_proposition_has_a_proof`. Every Id in the README's table of propositions must occur in `proofs/`. The postulates O1 to O6 are excluded. It passes: 50 Ids.
- H10 widened in mass (R10 updated). The sign of the residual Λ depends on the mass of the scalar as well as on the cutoff; TRANSLATION.md section 4 covers both as "the singular ends need physics".
- Re-read TRANSLATION.md section 5 after E1b and the E2 correction: no row contradicts another.

- E5 added (horizons). Its evaporation law is imported and is the crudest version (photons only). The number 3840π is only as good as that law; with greybody factors and more species the coefficient changes and the (M/m_Pl)⁴ scaling does not. (Proved as E5b for any constant g; a mass-dependent g, as species open up, is not treated.)

- R17: TRANSLATION.md said the traceless part of T_μν "is what the causal class responds to". That has no proposition behind it; in GR the Weyl curvature is sourced by the whole T_μν, non-locally. Replaced by what T3 proves: the traceless part is what a conformal matter sector can carry. Fixed.

- R18: E2 was written before its prior art was checked; it is Dicke's 1962 running-units argument (Faraoni and Nadeau 2007, read in the relevant sections). Relabelled known in README and TRANSLATION.md. The rule of round 1 (search before writing "ours") was kept this time only in that E2 had not been labelled ours.

- E6 added: the "bound clocks" edge moves from open to proved for stationary classical systems, using a known theorem (von Laue), labelled known from the start.

## Round 3 (2026-12-07)

- Section 5 of TRANSLATION.md extended with E5 and E6. E6 ties three earlier results together: P1 (duration as mass times proper time), A1 and A2 (where the mass comes from), and S2 (what O6 compares). No contradiction was found.
- The edge-case table now has three kinds of rows. Proved: conformal matter; bound clocks (classical, stationary); horizons (the lifetime). Imported: the quantum form of E6; frame equivalence. Open: singularities, the Planck regime, quantum states in general, black-hole interiors. Singularities are the deepest edge: by change 5 the principle itself says that results there are not objective until the cutoff is replaced by physics.
- Every Id in the README table still has a proof (automatic check passes).

- R19, the cause of R1 and of several lost edits: the working tree has CRLF line endings (core.autocrlf = true). Scripted replacements whose search text contained a newline matched nothing, and nothing reported it. The following were found missing and restored: the PRIOR ART and C5 notes in `closure.py`; the corrected docstring of E2 (R16); item 0 of PLAN.md (the fork proposed to the owner) and its translation items; the "Relation to general relativity" section of the README. Rule: normalise line endings before a scripted edit, and assert that the search text was found.

- H11 added: the principle (change 5) applied to its own edge. It turns a cutoff-dependent value into a cutoff-independent bound. The numerics near the edge are fragile (the 4-volume grows without bound there); the test checks only the ordering r(10¹²⁰) < r(10²⁴⁰) < edge.

## Round 4 (2026-12-07)

- R20: TRANSLATION.md section 3 named the strong equivalence principle as what excludes a composition-dependent variation; the principle that does so is the Einstein equivalence principle (universality of free fall and local position invariance). Fixed.
- R21: the introduction of section 4 said that neither theory says what happens in any of its rows, while three rows are proved. Fixed: the introduction now separates settled rows from those where the translation stops.

- R22: README's "What is not proved" said no transient was found and, in the next sentence, that H10's scalar is allowed, which reads as if H10 were the transient. It is not: H10's field is subdominant at the turnaround. Clarified.

## Round 5 (2026-12-07): Kaloper and Padilla 2015

Read: N. Kaloper and A. Padilla, "'The End'", arXiv:1409.7073v3 (2015), the parts on the cosmology (abstract, the closed FRW set-up, footnote 4, eq. 8 and the gauge constraint).

- R11, progress: they *take* spatially closed FRW. They do not claim a flat solution there, so H5 contradicts only the k ≤ 0 sentence of their 2014 paper, not their later work. Still open: whether they ever retracted or qualified that sentence.
- R11, a further search (2026-12-07, one query on sequestering in flat or infinite-volume universes) found no retraction or qualification of the k ≤ 0 sentence. It did find that the local version (arXiv:1505.01492, read) explicitly lets the volume be infinite, which is C5's free branch. H5 holds in the global branch only, and that is where the contradiction lies. Still open.
- R23, new: their footnote 4 says the kinetic energy dominates near the crunch, that τ^α_α diverges logarithmically, and that terminating at Planckian densities "renders the contributions from the singularity small in big universes". H10 finds that with a light scalar the cut-off singular contribution can dominate the residual Λ and set its sign, for cutoffs above about 10²⁶ times the turnaround density. The two statements may be about different comparisons: small against the cutoff scale (true), or small against the residual Λ (not true in H10). Their reference [2] is the 2014 paper (arXiv:1406.0711), already read in full. Its statement (after its eq. 30) is that the logarithmic contributions, "when properly cut off at the physical Planckian density surfaces", are "still much smaller than the cutoff". So their comparison is with the cutoff scale. H10's is with the residual Λ, which is many orders below the cutoff, and against that the singular contribution can dominate. Settled as two different comparisons; both statements stand. They also fix τ^α_α = 0 by choosing the origin of the linear field (their gauge constraint); in that model the residual is set to zero by choice, not computed.

- R24: PLAN step 2 expected an enhanced sensitivity of the ²²⁹Th clock to v/Λ_QCD. The first paper read (arXiv:2407.17526) gives enhancements for α and α_s only, not for m_q/Λ_QCD. The expectation is kept as written and marked not yet supported. A later search found K_q ≈ 10⁴ to 1.5 × 10⁵ in Flambaum's papers. Fadeev, Berengut and Flambaum 2021 was then read: K_q = −1.19 × 10⁴ for ²²⁹Th, with m_q in units of Λ_QCD. The expectation is now supported at the level of the coefficient. The bound itself waits for a measured drift, and it mixes in the α term (K_α = −0.82 × 10⁴). State: settled as far as it goes.

- E5b and E5c added after round 5. E5c uses the Bekenstein–Hawking formula as an import and makes no claim of novelty. One search was then made: the S^(3/2) law in Planck times is standard; the S² form in Compton ticks was not found stated, but it is elementary, so it is still not called new.

## Round 6 (2026-12-07)

- The README section on general relativity was re-read against TRANSLATION.md after E5b, E5c, H11 and the ²²⁹Th coefficient, and brought into line with them. The automatic check passes: every Id, E5b, E5c and E7 included, has a proof. E7, until then a docstring without a proof or a README row, now has both. H11 checked for the quartic potential: root 0.9707 at 10¹²⁰, edge 0.9863; the bound holds (now a test). At the end of the round the suite has 71 tests.
- R25: the README's section on GR cited E1 to E6 after E7 existed, and claimed the ²²⁹Th clock is "10⁴ times more sensitive" without the condition "at equal fractional precision". Fixed.

## Round 7 (2026-12-07, evening): the release and N6

- A release pipeline was added: the proofs run on every push, and only if they pass is the theory published as one document (PDF, HTML, Markdown) in the pre-release `document-latest`. A test checks that the assembled document has no relative link left.
- N6 computed from three read sources and one abstract. The Sr clock's own sensitivity to X_q is neglected; that is stated in the code. The α floor uses the 2σ bound on the drift of α from the same Yb⁺ comparison that gives N5.
- R27: DECISION-O5.md, as first pushed, gave the refuting measurement as "Ω_K < 0". Closed space has Ω_K < 0 (Ω_K = −k/(aH)²), so that is the opposite sign. Fixed in the next commit: Ω_K > 0 beyond errors refutes the global form. H8 and TRANSLATION.md had the sign right.
- H12 added. No expected outcome was written before the derivation; the rule of a step was broken here, and this is recorded instead of being written in afterwards. The model is imported. Its consequence for the global form is stated as open, not hidden: a repeating bounce means an infinite 4-volume. The first version of the proof failed its own series check (an unsimplified log 4 − 2 log 2) and was stopped by the test before any commit.
- C6 added: the expectation written in PLAN.md before the work ("the principle does not decide") was half wrong, and is kept as written. The principle fixes the averaging rule; it does not fix the history.
- N7 added with its expectation written in the code before the numbers, in the same commit, so the order is not documented. Regime (a) is exact and tested; (b) and (c) are order-of-magnitude estimates and are labelled so.
- The first published PDF (from `26165ee`, 34 pages) was checked page by page for pages 1 to 4. Table columns were equal width, so long statements were squeezed beside one-word Ids; the builder now weights columns by content. Three glyphs (≳, ≷, ≪) were missing from the PDF font and now fall back to DejaVu Sans.
- N8 added. The expectation (N4's price) was incomplete; the result is recorded as found. The attractor's equation is imported with its nonlinear term dropped, and the bound for it is an estimate (one value of β).
- R26, process: commit `96c372e` was pushed with the N6 test failing. The local chain `pytest | tail -1 && git commit` ignores pytest's exit code, because a pipe returns the status of its last command. Fixed in `e5557b9`. Rule: run with `set -o pipefail`. The new pipeline is the second guard: the workflow `document` publishes nothing for a commit whose proofs fail.

## Round 8 (2026-12-07, evening): coherence after N6 to N8, C6, H12, E6b

- O6's chain now reads in one line: N2 and N5 bound the drift today; N6 says the nuclear clock will tighten it by up to 38 times; N7 and N8 turn the drift bound into a bound on any shift since recombination for free and linearly damped fields (about 2 × 10⁻⁶ and 2.4 × 10⁻⁴). No row contradicts another. N4's tuned coupling is not the whole price of a percent-level shift; N8 adds a dissipation channel.
- O5's chain: C6 fixes the averaging rule by change 4; H11 and H12 make the singular ends a bound with a physical cutoff; DECISION-O5.md lays out the one choice left. No row contradicts another.
- The translation's quantum edge moved by one case (E6b). The general quantum field case is still open.

- N9 added as an estimate. No expected outcome was written before it; PLAN.md only named the question (the rule of a step was not kept). The window exists. The products are not checked, and the README says so.

- N10 added as an estimate from one read source (abstract and sections 4.1 to 4.2.3, through an agent's quotes). The shortest end of N9's window (lifetimes below 1 Myr) lies outside the range that bound covers. No expected outcome was written beforehand.

- Round 9: the standing table of BRIDGES.md (section 9) lacked every proposition added today (H11, H12, C6, E1 to E7, N6 to N10). Added, each with its novelty as far as the searches go.

- N11 added, an order-of-magnitude estimate with an imported decay rate. It closes PLAN step 4 with a proposal to the author (in PLAN.md): state the shift since recombination as below 2 × 10⁻⁶ unless a hidden sector decays the field.

- Round 10: the released v0.1.0 PDF (32 pages) checked on pages 2 and 3, the summary: it reads correctly. DECISION-O5.md brought up to H12, C6 and N11.

- A guard against prose drifting from proofs: `test_prose_numbers_match_the_proofs` recomputes seven numbers quoted in SUMMARY.md and the README (N5, N6, N7, N9, N10 with N4, H8) and fails if the text no longer matches. It passes.

- R11, settled as far as the literature goes (2026-12-07, second search). D'Amico, Kaloper, Padilla, Stefanyszyn, Westphal and Zahariade 2017 (arXiv:1705.08950, S-0029 in mass-confusion; the sentence is quoted in a search summary) say that the global form "picks out a universe with spatially compact sections, which is also temporally finite". Compact is weaker than closed: a flat torus or a compact hyperbolic space is compact with k ≤ 0. H5 and H6 are local Friedmann results and do not depend on the topology, so they add that compactness with k ≤ 0 is not enough for ordinary fluids; k > 0 is needed. No retraction of the 2014 sentence was found. The difference is stated, not resolved by the authors.

- H13 added. Its expectation was written in PLAN.md (after v0.1.0, step 3) in a commit before the computation. One potential, Λ = 0 and φ̇ = 0 at the turnaround.

- Round 11: E6c is an elementary identity, labelled so in BRIDGES.md; it is kept because it states E6's condition (isolation) and ties it to P3. H13 and E6c checked against TRANSLATION.md section 5: no contradiction.

- N6's main input read in the paper itself: the ratio and its error are as used, but the error is statistical; the systematics are announced for later. The README now states the condition.

- E6d added: ground state only, external nucleus, trace anomaly left out; stated so in its row. The expectation (PLAN after v0.1.0, step 4) was committed before the computation.

## Round 12 (2026-12-08): the layout

- The chapters moved to `docs/` under lower-case names (SUMMARY → summary, README → theory, TRANSLATION, DECISION-O5, BRIDGES, PLAN, REVIEW → translation, decision-o5, bridges, plan, review). `handover/` and `drafts/` moved to `archive/`. The root README became a landing page: links to the document, the chapters, the proofs by group, how to run, how it is published, the tree. Dated entries above keep the old file names as they were written.
- Found while moving: the check that every proposition has a proof matched Ids with a suffix b only, so E1c, E5c, E6c and E6d went unchecked. It now takes any one-letter suffix and also accepts the function name (`e1c_...`); all pass.
- New check: every relative link in the README and in `docs/` resolves.
- Publishing: the document is built on every push to any branch and on pull requests, kept as a workflow artifact with a summary; `main` and `v*` tags publish as before. A local pre-push hook (`tools/hooks/pre-push`) runs the proofs and the assembly before a push, which would have stopped R26 at the source.

## Round 13 (2026-12-08): figures, equations, the HTML

- Four figures are drawn from the proofs by `tools/figures.py` (the translation as a graph; H10 and H11 for three potentials; O6 against observation; the propositions by kind). Every plotted number is computed by `proofs/`, none typed in. The exponential potential's residual rises steeply between 10¹⁴⁰ and 10¹⁷⁰; checked on a finer grid, it is in the data. The figure's caption says so.
- The key relations are now LaTeX equations in the summary (P1, E6, S2, S3, C5, E5c, H11, H12). They are typeset by LaTeX in the PDF and as MathML in the HTML.
- The HTML follows the PDF's look: a serif text, booktabs-like tables, figures with captions, a fixed table of contents on wide screens, a top bar with the other formats, and light and dark modes.
- The README gained two tables: Einstein ↔ objectivity at a glance, and what is not translated yet. The latter separates what stops, what is open, and what has not been examined (gravitational waves, rotating or charged holes, cosmological perturbations).

## Round 14 (2026-12-08): translation is renamed correspondence

- "Translation" suggested two languages for the same content. The theories are not equivalent: objectivity contains general relativity as the sector with changes 2 to 5 frozen (E7) and says more in two places (O6, the global O5). The relation is a correspondence in Bohr's sense, with three parts: the dictionary, the correspondence limit, and the departures and edges. Renamed: `docs/translation.md` → `docs/correspondence.md`, `proofs/translation.py` → `proofs/correspondence.py`, the figure, the README sections ("Beyond the correspondence (yet)"), the chapter anchors. The Ids E1 to E7 are kept. Dated entries above keep the old name as written; only their links were changed so that they still work.

## Round 15 (2026-12-08): the space of theories

- Expected before computing: an axis for objectivity that ignores c would fail, and gravity-sourced variation would make the corners without gravity collapse. Both held (L3, L4). Not expected: the Newtonian corner keeps a free-fall effect while its clocks agree.
- The author asked whether every model has a gap that the map must show. It does: all three models treat a quantum corner as a point, while SEED and DESSERT work along the scale μ inside it. Added as L6 and as a third figure, the λ(μ) flow drawn with SEED's three-loop code from the handover.
- The ladder plan (Newton → SR → GR → objectivity → ?) is kept as written; it is one path through the space (the black arrows in the first figure). Its steps 2, 3 and 6 are covered by L1 to L5, the figures and the chapter. Steps 4 and 5 (the hypothesis map and the clock-precision figure) remain.
- Kept as limits of the work: Newton–Cartan is the careful c → ∞ limit of gravity, not checked here; Model B is assumed because the bounds use it, not derived.

## Round 16 (2026-12-08): the supplement from DESSERT and SEED

- The author brought DESSERT's summary (P3, P4, P7, P9, P10). Every number in it was checked against the study reports, and P10 was reproduced with SEED's three-loop flow from the handover (L7). Expected before the run: a jump of 0.011 to 0.012, rising with m_ρ, and β_λ near +7·10⁻⁵, independent of m_ρ. Result: 0.01125 to 0.01163, and 6.95·10⁻⁵ at every m_ρ. It held. The reproduction shares SEED's core with DESSERT, so it checks the run, not the physics.
- **Finding R28.** D4 read as if F1 and F2 can always be met. Its solution uses the Z2-odd portal scalar that DESSERT excludes as a thermal relic, together with heavy neutrinos, which DESSERT finds push the wrong way. Fixed: a dated note under D4's summary in theory.md. The phrase recommended for every repository is: "F1 can be met; F2 is met by none of the residents studied, so it fixes no mass."
- Two conventions to keep apart. SEED's D3 gives F2 failing by 1.34·10⁻⁴ at m_t = 170.97 GeV (the Standard Model point where F1 holds). DESSERT's +16.7·10⁻⁵ is the Standard Model at the measured top mass. Both are β_λ in d/d ln μ.

## Round 17 (2026-12-08, evening): A1, Model B derived

- Expected before computing: Model B is forced by a coupling to the trace. Result: half. The shape (φ ∝ 1/r ∝ U, with c⁻²) is forced; the amplitude d = 2M_Pl²/M_\*² is not, and L4's "no gravity, no objectivity" holds only if M_\* ∝ M_Pl. **Finding R29:** L4 and conclusion 1 of the chapter read as if the fold followed from the principle; it follows from an extra assumption. Fixed in L8, the chapter and the README; the old wording is kept in the Round 15 entry.
- Consequence for the graph plan: A2 to A4 stay valid for the shape; the size of the effect in A4 now carries d as a free parameter.

## Round 18 (2026-12-08, evening): A4, free fall against clocks

- Expected before computing: free fall beats clocks by about three orders. Result: 4·10⁵ (five and a half orders), from N5's own numbers (L9). The expectation was too small; nothing else changes.
- Scope kept explicit: the result is for a field sourced by gravity; a free field is not bounded this way.

## Round 19 (2026-12-08, evening): B3 and B2, the desert edge with two residents

- B3, expected before computing: no λ_s lets a single resident meet F2. Held: β_λ(M_Pl) at the F1 point is +7.1, +7.4, +8.7·10⁻⁵ for λ_s = 0.01, 0.03, 0.1 (L10). The portal's own term makes the 0.1 value larger than DESSERT's +6.96·10⁻⁵, which has the jump alone.
- B2, expected: both met, nothing predicted. Partly wrong: both are met, and the seesaw does turn the pair of conditions into a number, y_N = 0.27 ± 0.01 (M_N = 4.5·10¹³ GeV at 0.05 eV; L11). Kept as a conditional number: one neutrino, λ_s of order 0.1, one-loop thresholds, and M_N scales as 1/m_ν. **Finding R30:** my graph plan said the pair "may give one number"; it does, but only for these assumptions; not to be quoted without them.
- Not done: a check of L11 against DESSERT's own pipeline (P2 gates); the proposal B4 should ask for that.

## Round 20 (2026-12-08, evening): A2 and A3, the Newtonian corner

- A2, expected: clocks agree, free fall differs. Held, and sharper: the equivalence principle is broken at order c⁰, so standard Newton–Cartan (universal connection) is only the case s = 0 (L12).
- A3, expected: about 10³ weaker than MICROSCOPE. Result: 8·10⁵ weaker (L13). The isotope difference of Higgs-made fraction was not in my estimate. Only the abstract of arXiv:2005.11624 was read; the 2σ combination of statistical and systematic error is ours.

## Round 21 (2026-12-08, evening): A5, the hypothesis map

- The graph draws what the documents already say; no new claim. Choice to flag: O4 is drawn on a separate branch, because nothing here derives it from the selection rule. The edge O2 → O5 is the use of C3. O1 and O3 are shown feeding O6 as S1 to S4 use them.

## Round 22 (2026-12-08, evening): B1 and B4

- B1, expected: F2 is motivated, not implied. Held (L14). Wording fixed once before commit: the Standard Model value cited is D3's 1.3·10⁻⁴ at the point where λ = 0, not the 1.7·10⁻⁴ at the measured top mass.
- B4 is a proposal text in plan.md. Nothing was written in the DESSERT repository, whose rules are its own.

## Round 23 (2026-12-08, night): III3, the coupling scale

- Expected: M_\* tied to M_Pl with a coupling of order one is allowed. Result: M_\* > 9·10⁵ M_Pl (L15). **Finding R31:** the fold of the corners without gravity (L4) rests on a tie that needs α > 9·10⁵ or small charges; L8 had left the charges at one, a simplification. Stated in the chapter next to L8.

## Round 24 (2026-12-08, night): II3, the cosmological case

- Expected: consistent, and Friedmann when φ′ = 0. Held (L16). Only the homogeneous dust case is done; Schwarzschild with ε ≠ 0, gravitational waves and rotating holes are not (leaves II3 to II5 stay open except this one case). Not claimed: the CMB effect.

## Round 25 (2026-12-08, night): VI3, a fifth level

- Literature leaf done at the level of search snippets (the search is described in the chapter); no full text read. The expected outcome from the ladder plan held: the fifth level is discussed in quantum gravity and quantum information, not as a step of this ladder. Reviews to read are named in the chapter.

## Round 26 (2026-12-08, night): I1, the axiom table

- A table of what each postulate needs, read from the postulate table of chapter 2. It is not a proof of independence, and the chapter says so. O4 and O5 come out independent of the rule; O6 is the only member whose size needs an extra choice (L8, L15).

## State at the end of 2026-12-07

- **Coherent.** No two rows of TRANSLATION.md contradict each other (section 5). Every README proposition has a proof (automatic check). 27 findings were raised (R1 to R27); 26 are fixed, settled or recorded. One is open: R12 (the choice of O5's form, which is the author's; now laid out in DECISION-O5.md).
- **Universal translation.** Einstein's theory is this theory with changes 2 to 5 frozen. The map is proved where it is exact (E1 to E1c, E2 for matter, E4) and where it differs (O6; the global O5). Its edges are classified: settled (conformal matter, bound clocks including the relativistic Dirac case, with isolation as the condition: E6 to E6d; the Hawking lifetime), objective only as a bound (singular ends, H11), and silent (the Planck regime, general quantum states, black-hole interiors).
- **O6, priced.** The falsifier is one table in the README. A percent-level shift since recombination is ruled out for free and linearly damped fields (N7, N8). It is allowed only for a field that decays invisibly within a window of lifetimes, with a minimum coupling, a tuned universal coupling and a hidden sector (N9 to N11). *Noted (2026-12-25): tuning the universal coupling is not enough; free fall toward the Sun excludes that coupling unless an unspecified hidden sector screens the field (notes at N4 and N10 in [theory.md](#ch-theory)).*
- **Released.** Every push to `main` whose proofs pass publishes the theory as one document: the pre-release `document-latest` and GitHub Pages. The first fixed version is `v0.1.0`.
- **Weakest points.** Results at the singular ends rest on three potentials, two initial states and a cutoff (the bound of H11 removes the cutoff; H13 shows that a potential-dominated start does not remove the bang's end). N6's sensitivity uses a statistical error; the systematics of the Th/Sr ratio are not yet published. E5's number rests on the crudest evaporation law; its scaling does not (E5b), and a mass-dependent emission coefficient is not treated. The principle's selection rule is not refutable by a null result (Kretschmann). The frame equivalence behind E2 may fail quantum mechanically.

## How to review again

Run `python -m pytest -q`. Read each README row against its function. Check that TRANSLATION.md section 5 still holds after any new proposition. Add a round here with new numbers.
