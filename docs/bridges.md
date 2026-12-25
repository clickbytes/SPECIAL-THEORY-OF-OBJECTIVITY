# Bridges to established physics

Before the theory derives anything of its own, each of its parts is tied to the established result it stands on. A bridge has four parts: the known framework, the known result re-derived here in our notation, the literature with an honest mark of how far it was read, and what the bridge shows about our own claim.

Marks: **[abstract]** the arXiv abstract page was read by an agent on 2026-12-07 (title, authors, journal, abstract; not the text). **[memory]** recalled, not read: a pointer to what must be read, never a support. Propositions B1 to B7 are in [`proofs/bridges.py`](../proofs/bridges.py); S, T and D in the other files of `proofs/`.

## 1. The five changes of description

| # | Change | Group of changes | Its invariants | Established result (re-derived here) | Literature |
|---|---|---|---|---|---|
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

Propositions N1 to N5, [`proofs/core_numbers.py`](../proofs/core_numbers.py). Ground: Damour and Donoghue 2010, arXiv:1007.2792, Phys. Rev. D 82, 084033, **read in full** (the arXiv PDF, text extracted on 2026-12-07; their equations 13, 64, 71 to 76, 86, 89, 90, 112 and Table 1 are used as printed).

- **N1, the mapping (proved).** The two-origin model of S2 is the dilaton framework with α held fixed (d_e = 0) and every fermion mass following the Higgs value (d_me = d_m̂ = d_δm = d_h). Then α_A = d_g + (d_h − d_g)(Q_m̂ + Q_δm + Q_me)_A: our f_A − f_B is their charge difference. Gate: their Table 1 is reproduced to 0.2 % for seven elements. Using the full charges (eqs. 73 to 75) the Ti−Pt difference is −2.83 × 10⁻³ (their simplified eq. 87 gives 3.33 × 10⁻³ in magnitude).
- **N2 (computed).** MICROSCOPE's η(Ti, Pt) = [−1.5 ± 2.3 ± 1.5] × 10⁻¹⁵ (Touboul et al. 2022, arXiv:2209.15487 **[abstract]**), at |central| + 2σ, gives |d ln(v/Λ)/dU| < 2.5 × 10⁻¹² (by DD eq. 112 this is the rate at which the ratio of the two scales may follow the Newtonian potential).
- **N3 (computed).** Between the Earth's surface and infinity v/Λ differs by less than 1.7 × 10⁻²¹; in the Sun's field at 1 au by less than 2.4 × 10⁻²⁰.
- **N4 (computed, conditional).** If ln(v/Λ) moved by 0.02 since recombination (the size C-0011 of mass-confusion quotes) while the field moved by Δφ = 1 (reduced Planck units), the universal coupling must satisfy |d_g*| < 8.7 × 10⁻¹¹: d_g must cancel −0.093 (d_h − d_g) to 3.3 × 10⁻⁸. For Δφ = 0.1, to 3.3 × 10⁻¹⁰. (Damour and Donoghue's dimensionless field is the canonical field divided by √2 reduced Planck masses; their couplings here are d_q = √2 Δ/Δφ.)
- **N5 (computed).** One table of what each kind of measurement allows for ln(v/Λ), using d ln(m_e/m_p) = 0.952 d ln(v/Λ) (the proton's quark-mass fraction 0.048, DD eq. 64; this counts only the u and d quarks, and with the strange quark, FLAG 2024 fractions 0.093 to 0.109, the factor is about 0.91 to 0.89 and the bounds from clocks and quasars weaken by 5 to 7 %, not included below):

| Measurement | Bound on the shift of ln(v/Λ) | Source **[abstract]** |
|---|---|---|
| free fall, Ti−Pt | < 2.5 × 10⁻¹² per unit potential | Touboul et al. 2022 |
| Yb⁺ against Cs clocks, coupling to potential | < 1.0 × 10⁻⁶ per unit potential | Lange et al. 2021, arXiv:2010.06620, PRL 126, 011102 |
| Yb⁺ against Cs clocks, drift today | < 1.04 × 10⁻¹⁶ per year | same; computed from the measured frequency ratio −3.1(3.4) × 10⁻¹⁷ per year at fixed α and Yukawa couplings |
| H₂ absorption in quasars, z = 2.0 to 4.2 | < 5.3 × 10⁻⁶ in total (3σ) | Ubachs et al. 2016, arXiv:1511.04476, Rev. Mod. Phys. 88, 021003 |
| methanol absorption in one galaxy, z = 0.89 | < 4.2 × 10⁻⁷ in total (2σ; one sight line) | Kanekar et al., arXiv:1412.7757 |
| ¹⁴⁹Sm resonance in the Oklo reactor, 1.8 billion years ago | < 4 × 10⁻⁹ in total (2σ), if the shift does not oscillate, counting u and d quarks only (no strange-quark term) and taking the solution with no shift (another allows about 1 × 10⁻⁸) | Flambaum and Wiringa 2008, arXiv:0807.4943 (passages read in EUREKA R309, outside this repository) |
| primordial helium, nucleosynthesis | between −3.5 × 10⁻³ and +7 × 10⁻³ (about 2σ), if the deuteron binding in units of Λ falls as the quark mass rises (d ln(B_D/Λ)/d ln(m_q/Λ) ≤ −0.41), with α, the Yukawa couplings, G_N Λ², the baryon-to-photon ratio and three neutrino species held fixed and the strange quark and the errors of the matrix left out; one 2024 calculation still allows 1 %. N12 quotes other windows, on δv/v with other premises | EUREKA R315 (E-270), outside this repository, from the matrix of Dent, Stern and Wetterich 2007, arXiv:0705.0696, and deuteron calculations (passages read there) |
| CMB with BAO, z ≈ 1100 | < 1.9 × 10⁻² in total (m_e alone varied, central +0.0039 ± 0.0074) | Hart and Chluba 2018, arXiv:1705.03925, MNRAS |

**What bridge 2 decides.** The free-fall bound is five to six orders stronger than the clocks on the same coupling, as DD foresaw for α. A shift of v/Λ of a few percent at recombination is not excluded by the CMB with BAO at 2σ, but it must fall by a factor of more than 3,000 by z ≈ 4 (quasars), and the field that carries it must have a universal coupling tuned to zero to about 3 parts in 10⁸ or better (N4). The core of the theory (O6) is thus bounded: **any non-universal breaking of scale today is below 2.5 × 10⁻¹² per unit potential; with a coupling linear in the field a cosmological one needs a switch-off and a tuning, both stated as numbers (for a quadratic coupling see N12).** Novelty: *known* mechanism (DD; Uzan); the table and the tuning number for the recombination electron are this repository's arithmetic, not searched for as prior art.

**Caveats.** (i) In DD's framework a change of v with a fixed high-scale QCD coupling also changes Λ through the heavy-quark thresholds; the model here treats v and Λ as independent and so bounds the combination that moves relative to Λ. (ii) The CMB row varies m_e alone; in the two-origin model the proton moves by 4.8 % of the shift as well, which is neglected there. (iii) All bounds except DD and the Oklo and helium rows are from abstracts.

## 4. Bridge 4: the trace anomaly (done 2026-12-07, one loop)

[`proofs/anomaly.py`](../proofs/anomaly.py). A1: a mass made by dimensional transmutation satisfies M = −β ∂M/∂g, so by Feynman–Hellmann it is entirely the β-function (gluon) term of the trace; this is the textbook statement that the nucleon mass is the trace anomaly **[memory]**, re-derived from B6. A2: for m = aΛ + bv the anomaly term and the classical mass term return the two origins of S2 separately: the decomposition used by N1 to N5 is the decomposition of the trace. A3: a plasma with p = T⁴F(g(T)) has ε − 3p = T⁴ β F′(g), the "interaction measure" of thermal field theory **[memory]**; hence the epoch above the electroweak transition is not traceless. This corrects the reading of the session of 2026-12-07 ("matter does not tick in the desert"): the classical clock stops, the quantum one does not. Time-matters issue #37 is told.

## 5. Bridge 3: fixed against dynamical structure (done 2026-12-07)

[`proofs/absolute.py`](../proofs/absolute.py). Giulini 2007, arXiv:gr-qc/0603087, Lect. Notes Phys. 721, 105, **read in full**: Definition 7 ("Any field which is either not dynamical or whose solutions are all locally diffeomorphism equivalent is called an absolute structure"); Moser's theorem, by which "the metric volume elements modulo constant factors are absolute elements in pure gravity"; Geroch's counterexample (nowhere-vanishing vector fields are all locally equivalent, so a fluid's four-velocity would count as absolute), which shows the definition is not final.

- **F1** re-derives the local half of Moser's statement: a density is set to 1 by y₁ = ∫ρ dx₁. A single scale has no local content.
- **F2**: a ratio of two scales is a scalar and survives every change of description; this is the precise sense in which time-matters D3-008 ("only differences between kinds of matter are observable") is a statement about absolute structure.
- **F3**: the Standard Model with gravity holds two dimensionless ratios fixed, v/M_Pl and Λ_QCD/M_Pl; they are absolute structures by the first clause of Definition 7.

**What it decides.** Of the three outcomes written in plan.md before the work, the first holds: exactly one dimensionful scale (M_Pl) is fixed once units are chosen, and the principle's content is the demand that the two ratios be fields. The second (a second fixed scale) does not occur. The third (no workable definition) holds in part: Geroch's example shows Definition 7 can misclassify, so the selection rule is applied here only to scalar ratios, where it is unproblematic. **The principle is a selection rule that cannot be refuted by a null result; O6 is the testable part.**

## 6. Bridge 6: the closure premise, and the first derivation (2026-12-07)

[`proofs/closure.py`](../proofs/closure.py). Kaloper and Padilla 2014, arXiv:1309.6562, Phys. Rev. Lett. 112, 091304, **read in full**. Their eq. (3), M²_Pl G^μ_ν = T^μ_ν − ¼δ^μ_ν⟨T⟩, with ⟨·⟩ the 4-volume average over the whole history, finite only for a universe finite in space-time; "the universe will collapse in the future" is their stated consequence.

- **C1 (bridge).** Averaging the trace of eq. (3) gives ⟨R⟩ = 0; the premise that T4 had to assume is a theorem inside sequestering, and Λ = κ⟨T⟩/4 follows.
- **C2 (bridge).** A constant vacuum energy drops out exactly.
- **C3 (ours).** P1 turns ⟨T⟩ into the Compton phase of all matter: Λ_res = −(κħ/4)Φ/V₄. The sign follows from T1: any source with p ≤ ρ/3 gives T ≤ 0.
- **C4 (ours).** Averaged over the history so far, |Λ_res|/Λ_obs = 0.41 (t₀H₀ = 0.951, H₀∫a³dt = 0.268).

**What it decides.** For the optional hypothesis ΔΛ = 0 (global sequestering), O5 stops being a postulate. There P1, P2 and O5 together give a statement that connects the clock of matter to the vacuum curvature: Λ is set by how much all matter has ticked, per unit 4-volume. The magnitude is right to within a factor of order one over the history so far; the sign is opposite to the observed dark energy, so with ΔΛ = 0 the present acceleration is not the residual Λ. **Novelty, after a search on 2026-12-07:** the relation Λ ∝ ⟨T⟩ is Kaloper and Padilla's; the negative sign for homogeneous fluids with w < 1/3 is Avelino's (arXiv:1410.4555); the size is Lombriser's (arXiv:1901.08588, read in full: "an immediate collapse at the current epoch would account for 81% of the observed value" with the factor ½ of his framework, i.e. 0.41 with ¼; now a test). Lombriser also shows that averaging over isolated collapsing cells rather than the homogeneous background gives a positive Ω_Λ = 0.704, so C3's sign holds for the homogeneous average only. Ours is only the reading of ⟨T⟩ as the Compton phase of all matter.

## 7. Synthesis: sequestering and the selection rule (2026-12-07, ours)

[`proofs/synthesis.py`](../proofs/synthesis.py). Matter in Kaloper and Padilla's action couples to λ²g; every physical mass is λm (G1). λ therefore carries no composition-dependent charge and no equivalence-principle signal (G2). Of the two ratios that F3 found fixed, sequestering turns the overall one into a quantity set by the history and leaves v/Λ_QCD alone (G3). The selection rule is thus met in the half that observation cannot reach and left open in the half that N2 bounds to 2.5 × 10⁻¹² per unit potential. What remains for the theory to supply is a dynamics of v/Λ_QCD, already priced by N4.

## 8. Self-consistent histories (2026-12-07; H1, H4 to H6 ours, H2 and H3 Avelino's)

[`proofs/selfconsistency.py`](../proofs/selfconsistency.py). Under sequestering the residual Λ is the average of the history it shapes. For dust: flat space gives x = |Λ|/(κ⟨ρ⟩/4) = 2 for every Λ (H1, exact), so no flat history closes on itself; a closed cycloid with Λ = 0 gives x = 0 (H2); in between, closed space with Λ < 0 reaches x = 1 at a unique point, u* = (|Λ|/3)/(k/a²_max) = 0.938 (H3). **Prior art found and read in full:** P. P. Avelino, "Vacuum energy sequestering and cosmic dynamics", arXiv:1410.4555 (2014), computes closed self-consistent histories for one fluid of constant w; his Fig. 5 is our ratio as a function of w, with analytic limits 3 and −2/3. `avelino_ratio(w)` reproduces that curve (monotonic; 2.69 at w = −0.3, 0.938 at w = 0, 0 at w = 1/3, −0.649 at w = 0.9) and is a test. H3 is therefore *known*; only H1 (the exact flat value x = 2) and the reading through P2 are ours.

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
|---|---|---|
| The cGh cube, its eight corners and its edges as limits (L1, L2) | Bronstein; Zelmanov 1967; Okun 1991; a hypercube with k, Okun 2002; Milgrom's a₀ proposed as a constant, 2024 | known; re-derived |
| A fourth axis ε for varying ratios of scales; Models A, A′, B; the fold of the corners without gravity (L3, L4) | ours, built on the Damour–Donoghue form already used in N2 | not found in two web searches (described in [theory-space.md](theory-space.md), section 1); not claimed new beyond that |
| The Newtonian corner of objectivity: absolute time with composition-dependent fall (L4) | the free-fall side is the known equivalence-principle signal of varying constants (Damour–Donoghue); placing it on the cube is ours | known physics, new placement |
| Time carried as count × Compton time (L5) | P1 restated | restatement |
| The desert as the edge QFT → quantum gravity, the coordinate μ missing from the cube (L6) | ours; the flow is SEED's, the meter DESSERT's | arithmetic and limits; the reading is ours |
| Who fills the edge: F1 met by a boson, F2 by none of the residents studied (L7) | DESSERT P3, P4, P9, P10; SMASH is Ballesteros, Redondo, Ringwald and Tamarit | DESSERT's result, reproduced here with SEED's flow; not ours |

## 9. Standing of each proposition after the bridges

| Proposition | Novelty |
|---|---|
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
