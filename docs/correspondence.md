# Correspondence: Einstein ↔ Objectivity

General relativity is the principle of objectivity for one change of description, the change of coordinates. It keeps the constants G, Λ and every particle mass fixed. The theory of objectivity adds four more changes: units, reference clock, labelling of a history, and renormalisation scale.

The two theories are not two languages for the same content: objectivity contains general relativity as a special case and says more in two places (O6, and O5 in its global form). Their relation is therefore a **correspondence**, in the sense of Bohr's correspondence principle: the new theory must give back the old one wherever the old one has been tested. This page has three parts. The **dictionary** (section 1) says how each statement of one theory reads in the other. The **correspondence limit** (section 2) is the condition under which the two make the same predictions: general relativity is the sector of objectivity in which changes 2 to 5 are frozen (E7). The **departures and edges** (sections 3 and 4) say where the theories differ, and where both are silent. Each row names the proposition that carries it; the propositions are in [`proofs/correspondence.py`](../proofs/correspondence.py) (E1 to E4) and the files the rows cite. Kinds of entry are kept apart: **proved** (a proposition fails if the statement is false), **identity** (true by definition, recorded for the dictionary), **imported**, **postulate** and **open**.

[Finite-time E6 note](moving-calorimeter.md) derives the endpoint correction for a changing classical apparatus and tests when the accumulated trace can decrease. The general clock interpretation remains open.

## 1. The dictionary

| Einstein (general relativity) | Objectivity | Standing |
|---|---|---|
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
|---|---|---|---|
| Composition-dependent variation of scale | possible; it is the theory's only observable new content (O6). With a linear coupling a free field cannot carry it across cosmic time above about 2 to 3 × 10⁻⁶ (N7) and a decaying one can, within a window of lifetimes (N9); a quadratically coupled free field may carry more (N12). *Noted (2026-12-25): the window of N9 follows from drift and decay alone; for a shift of 10⁻² free fall toward the Sun excludes the coupling it needs, unless an unspecified hidden sector screens the field (note at N4 in [theory.md](theory.md)).* | excluded (Einstein equivalence principle: universality of free fall and local position invariance) | free fall (η < 2.5 × 10⁻¹² per unit potential, N2), clock ratios (N5); next, the ²²⁹Th nuclear clock, expected to be much more sensitive to v/Λ_QCD than an atomic clock, by a factor not yet established (N6) |
| The value of Λ | fixed by the history in the global form | free | a measured Ω_K > 0 (open space) or a dark energy still constant at the turnaround ends the global form (H5, H8) |
| The fate of the universe | finite: a crunch, in the global form | any | the same tests |
| The meaning of time at T = 0 | a massless particle has no proper time; a plasma keeps a trace by the running (A3); O2 says nothing about a part with T = 0 | proper time is defined for massive observers only; same conclusion for null curves | none: the readings agree |

## 4. Edges: where the correspondence stops

These are the places where one might expect the correspondence to break. Some turn out to be settled: conformal matter, bound clocks (classical, stationary) and the Hawking lifetime are proved. At the others the correspondence does not fail; it **stops**, because neither theory as stated says what happens. Each row says which case it is, and what would be needed.

| Region | What happens to the correspondence | Standing |
|---|---|---|
| **Singularities** (bang, crunch, black-hole interiors) | T and ⟨T⟩ are integrated up to a cutoff. For matter stiffer than radiation near the singularity the integral grows like ln(1/a) (H7, H9). The sign of the residual Λ then depends on the cutoff (H10). By change 5, a result that moves with a regulator is not objective, so H10's value is a demand on physics beyond the cutoff, not a prediction. What survives every cutoff is a bound (H11): the residual rises with ln(cutoff) but stays below the largest Λ at which the history still recollapses. Checked for three potentials (quadratic, quartic and exponential). The bang end is generically kinetic, even with most of the turnaround density in the potential, so assuming that the history begins with inflation does not remove the bang's logarithm (H13). In one physical model of the end, an effective bounce at density ρ_c, the cutoff is no longer a choice: the bounce acts exactly as a cutoff at 4ρ_c (H12). A repeating bounce, however, conflicts with the global form's finite 4-volume. GR itself is incomplete there (singularity theorems). | **open**: the theory is silent until the singular ends are described by physics |
| **The Planck regime** (ρ ≳ ρ_Pl) | Both the metric description and the unit M_Pl lose their meaning. O4 (λ and β_λ close to zero at M_Pl) is a postulate about this boundary, not a description of it. | **postulate** (O4), otherwise open |
| **Conformal matter** (radiation, massless fields, a theory at a fixed point) | T = 0 classically, so this matter adds nothing to the trace. For massless particles GR agrees: null curves have no proper time (P3). O2 does not decide what can be counted inside such matter. With interactions the anomaly restores T ∝ β (A3). | **proved** (classical, one loop) |
| **Quantum states of fields** | P1 is proved for classical point matter only. Whether ⟨T⟩ in a quantum state counts ticks is not shown. For an energy eigenstate of a closed system, the stationarity argument of E6 applied to expectation values gives ⟨∫T^ij⟩ = 0 and so ⟨∫(−T)⟩ = E. This is the basis of the trace-anomaly decomposition of the proton mass, which connects to A1 and A2 (imported, not proved here; normalisation of momentum eigenstates needs care). The equivalence of frames that E2 relies on may also fail at the quantum level (Faraoni and Nadeau 2007). | **open** |
| **Bound clocks** (atoms, nuclei) | For a stationary, closed system the stresses integrate to zero (von Laue 1911), so ∫(−T)d³x = Mc² with M the total mass, binding energy included (E6). So the clock's accumulated scale breaking is Mτ: a bound clock reads its whole mass, not the sum of its parts' rest masses. | **proved** classically for stationary systems (E6; the theorem is known), and for non-relativistic hydrogen in any energy eigenstate (E6b, the quantum virial theorem). Relativistically too: the Dirac electron's ticks equal its energy to all orders in Zα (E6d). The condition is isolation: light in a periodic box is stationary but reads no mass (E6c, consistent with P3). Self-gravity is a second condition: the trace integral of a star is Mc² − 6∫PN dV (E10). Relativistic quantum bound states and non-stationary systems: **open** |
| **Infinite universes** | The 4-volume average is not defined. The global form excludes them (matter scales vanish, D'Amico et al. 2017); the local form allows them, with ΔΛ free. | **proved** as a dichotomy (C5); the theory takes the local form, which allows them; whether the world is like that is not shown |
| **Horizons** | The causal class is the same in both theories; nothing in the five changes alters it. The Hawking lifetime corresponds to a pure number: a hole lives 3840π (M₀/m_Pl)⁴ of its own Compton ticks (E5), about 8 × 10¹⁵⁵ for a solar mass. Its radiation is massless and adds nothing to the trace (P3). The interior singularity is the edge of the row above. | **proved** given the imported evaporation law; the (M₀/m_Pl)⁴ scaling holds for any constant emission coefficient (E5b), only the prefactor depends on the species. With the imported Bekenstein–Hawking entropy, the lifetime in ticks is S²/(64π²g), i.e. 240 S²/π for E5's law (E5c). The entropy needs no translation (a pure number); its microscopic origin is **open**; the interior is **open** |

![The singular ends (H10, H11). For three potentials the self-consistent residual Λ changes sign as the cutoff rises, so its value is not objective; it never passes the edge beyond which the history no longer recollapses, and that bound is. The steep rise of the exponential case between 10¹⁴⁰ and 10¹⁷⁰ is in the data, not an artefact of the grid.](figures/singular-ends.svg)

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

A contradiction between rows would be a defect of the theory; none is known. The review of the repository as a whole is [review.md](review.md).

## 6. What each reader sees (2026-12-16)

The static metric is ds² = N²(−c²dt² + h): a rate field N times an optical geometry h. Each reader sees one part and misses another. The misses are stated counterexamples or bounds. The same table, with SIRA's numerical results, is in SIRA `research/notes/A94-readers.md`.

| Reader | Reads | Does not see | Row |
|---|---|---|---|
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
|---|---|---|
| uniform Newtonian sphere | 0.5 | |
| Earth (PREM) | 0.79 | |
| 1.4 M☉ SLy neutron star | 1.11 | |
| Sirius B | 1.76 | against its measured redshift |
| Sun (Model S) | 4.02 | |

It measures how far the mass is concentrated toward the centre. SIRA computes it in `research/notes/A94-readers.md`.
