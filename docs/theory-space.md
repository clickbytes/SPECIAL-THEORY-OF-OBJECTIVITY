# The space of theories: Newton, Einstein, quantum theory and objectivity

The correspondence (chapter 3) puts objectivity next to general relativity. This chapter places both in the whole space of theories, together with the sibling projects, and says what the map leaves out.

## 1. The known map: the cGh cube

Physical theories can be placed by which universal constants they keep finite: 1/c (relativity), G (gravity) and ħ (quantum theory). This gives a cube. Its eight corners are Newtonian mechanics, special relativity, Newtonian gravity, general relativity, quantum mechanics, quantum field theory, Newtonian gravity with quantum mechanics, and quantum gravity. Each edge is a limit, for example special relativity → Newton as 1/c → 0. The scheme goes back to Bronstein. Zelmanov (1967) made it a cube, and Okun reproduced it (1991) and discussed a hypercube with Boltzmann's k as a fourth axis (2002). A 2024 paper proposes Milgrom's acceleration a₀ as a new constant. One known objection: Newtonian gravity is not a plain c → ∞ limit of Einstein's theory; the careful limit is the Newton–Cartan theory.

*Search, described:* two web searches on 2026-12-08 ("cGh cube Bronstein Zelmanov Okun"; "cube of theories extended fourth axis varying constants"). Neither found an axis for varying ratios of scales. This is not a claim that none exists.

## 2. Objectivity is an axis, not a corner

Every corner of the cube keeps every ratio of scales constant. Objectivity lets the ratio v/Λ_QCD vary (O6). It is a fourth axis, ε, and the hypercube (1/c, G, ħ, ε) has sixteen corners:

![The space of theories. The cGh cube (left) is ε = 0. Objectivity's axis ε gives a second cube (right). Corners are coloured by standing. The ladder Newton → special relativity → general relativity → objectivity is one path through the space. The desert, the edge from quantum field theory to quantum gravity, is where SEED and DESSERT work.](figures/theory-space.svg)

How the new axis depends on the others is not fixed by the picture. It depends on what makes the ratio vary, so three models were computed (proofs [`theory_space.py`](../proofs/theory_space.py), L3 and L4):

| Model | What sources the variation | Are the limits consistent? | Consequence |
|---|---|---|---|
| A | an independent field with ε per unit length | **no**: 1/c → 0 gives an infinite force | rejected (L3) |
| A′ | the same with ε per unit c⁻² | yes | ε is a full fourth axis; all sixteen corners are distinct |
| B | matter, through gravity (the form in which N2 bounds O6) | yes, every order of the limits | the corners without gravity fold onto ε = 0 (L4) |

![Left: whether the two orders of the limits agree on each face of the classical cube (1/c, G, ε), in each model. Right: what each corner sees in Model B. In the Newtonian corner of objectivity, clocks of different matter agree but the matter falls differently.](figures/theory-space-limits.svg)

**Model B follows from a coupling to the trace, with one condition (L8).** A light scalar coupled to the trace T of matter, which the principle singles out (T1 to T5), gives a field proportional to 1/r, hence to U, with the factor c⁻² that U carries. That shape is forced. The strength is not: it is d = 2M_Pl²/M_\*², where M_\* is the scale of the coupling. If M_\* is tied to the Planck mass, d is a pure number and the effect vanishes with G, so the corners without gravity fold. If M_\* is an independent scale, the field survives G → 0 as a fifth force of its own strength, and the corners do not fold. So "objectivity needs gravity" is a statement about where M_\* comes from, not about the principle. The free-fall bound sharpens this (L15): d < 2.5·10⁻¹² needs M_\* > 9·10⁵ M_Pl, so the tie to the Planck mass holds only with an unexplained factor of a million, or with small charges. *Expected before computing:* a coupling of order one is allowed. It is not.

**Model B is the form this theory uses.** The O6 bounds are stated per unit potential U = GM/rc² (N2, after Damour and Donoghue). In it, objectivity depends on every other axis. It needs G, or it vanishes (L4). It carries the factor c⁻², or its limits fail (L3). It counts time in units of ħ (L5), and it is defined at the bottom of a flow whose top needs ħ and G (L6).

## 3. The gap in every model: the corners are points, a quantum corner is a flow

Each model above treats a corner as one theory. A quantum corner is not one theory. Its couplings run with the renormalisation scale μ, change 5 of the principle, so it is a line of theories. The edge from quantum field theory to quantum gravity is that line, from the electroweak scale to M_Pl = √(ħc/G). It is 16.7 decades long, and it is the desert. Its length diverges as G → 0 and collapses as ħ → 0, so the foundation O4 (λ and β_λ close to zero at M_Pl) can stand only where ħ, G and 1/c are all non-zero: on the edge into the quantum-gravity corner (L6).

![Inside the quantum corners: the Higgs self-coupling λ(μ) along the desert, with SEED's three-loop Standard Model flow. At the measured top mass λ(M_Pl) = −0.0103 (D3). The foundation λ(M_Pl) = 0 needs m_t = 170.97 GeV in the Standard Model alone, or a contribution from the desert: the dashed line is a boson with a vacuum value at 10⁹ GeV whose jump meets F1 but leaves β_λ(M_Pl) ≠ 0 (L7); DESSERT's budget for an empty desert is |D| < 0.0019. Objectivity's ratio v/Λ_QCD sits at the bottom of the same axis.](figures/theory-space-flow.svg)

**What can fill the edge (L7, from DESSERT).** The meter reads: if λ vanishes at M_Pl (F1), the desert must add about +0.011 to λ. Only bosons can add; fermions such as heavy neutrinos subtract (DESSERT P3).

| Resident on the edge | Mass range on the μ axis | F1 (λ = 0 at M_Pl) | F2 (β_λ = 0 at M_Pl) | Source |
|---|---|---|---|---|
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

![The shape of the space of theories after L4, L6 and L7: the cGh cube with objectivity's layer built only on the face with gravity (twelve corners, not sixteen), the ladder Newton → SR → GR → objectivity, the edge from quantum field theory to quantum gravity drawn as the desert in the scale μ with what can fill it, and the region with both ħ and G where every open question lies](figures/theory-space-shape.svg)

## 4. Where the sibling projects sit

| Project | Where on the map | What it supplies |
|---|---|---|
| [time-matters](https://github.com/clickbytes/time-matters) | the objectivity corner and its clocks | changes 2 to 4: units, the reference clock, the labelling of a history |
| [SEED](https://github.com/clickbytes/seed) | the μ coordinate inside the quantum corners; the edges as limits | the three-loop flow; its finding F006, that exact limits link laws (the Newton limit of special relativity among them), is the cube's edges measured in a corpus |
| [DESSERT](https://github.com/clickbytes/dessert) | the desert edge, QFT → quantum gravity | the meter D for what the desert contains, the budget B = 0.0019, twelve closed studies |
| [mass-confusion](https://github.com/clickbytes/mass-confusion) | the ε cube | paradoxes read as differences of scale between kinds of matter (O6) |
| [quasars](https://github.com/clickbytes/quasars) | the edge general relativity → quantum gravity, at horizons | the end of a black hole's life; here E5 to E5c |

## 4b. Time across the ladder, measured

In Model B the two kinds of test are not equal. Free fall (MICROSCOPE) bounds the variation per unit potential at 2.5·10⁻¹², the best clock comparison at 1.0·10⁻⁶: free fall is tighter by a factor 4·10⁵ (L9). At the Earth's surface that leaves a shift of ln(v/Λ) below 1.7·10⁻²¹, which a clock pair sees times (f_A − f_B) < 1. The ladder's own signals are far larger: 1.2·10⁻¹² for special relativity at the equator and 7·10⁻¹⁰ for general relativity.

![Time across the ladder, measured: the fractional rate difference of two clocks at the Earth's surface. Newton gives none, special relativity 1.2·10⁻¹² at the equator, general relativity 7·10⁻¹⁰. For objectivity in Model B the bound from free fall leaves at most 1.7·10⁻²¹, three orders under the best clocks.](figures/theory-space-time.svg)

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

![The hypotheses of the theory as a graph: the selection rule, O1 to O3 and O6 (proved in the models stated), the postulates O4 and O5, and the tests that bound or would refute them. O4 hangs on a separate branch: it does not follow from the rule.](figures/hypothesis-map.svg)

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
|---|---|---|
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
|---|---|---|
| 1 | Objectivity is not a new corner but a new axis. In the form its bounds take (Model B), that axis exists only where gravity does, and it depends on every other constant: G (L4), c (L3), ħ (L5, L6). That it needs gravity holds if the coupling scale is tied to the Planck mass; otherwise the corners do not fold (L8). | proved in the models stated; the tie is an assumption |
| 2 | Its Newtonian corner has absolute time but composition-dependent free fall. Free-fall tests (MICROSCOPE) probe that corner; clock comparisons probe the relativistic one. In Model B free fall is the sharper test by 4·10⁵ (L9). | proved (L4); numerical (L9) |
| 3 | Every gap of the theory lies in one region: the corners where ħ and G are both non-zero, and the desert edge that leads there. | follows from L6 and chapter 3, section 4 |
| 4 | The cube misses a coordinate, the scale μ. SEED and DESSERT work on exactly that coordinate, and O4 is a condition at its top end. | proved (L6); O4 itself is a postulate |
| 5 | Time can be carried across the whole map as ticks times the Compton time, except for light and between kinds of matter when ε ≠ 0. | proved (L5, P3, S2) |
| 6 | On the coordinate μ the foundation O4 splits: F1 can be met by a boson almost anywhere along μ (a singlet with a vacuum value, or SMASH between 10⁸ and 4·10¹⁰ GeV); F2 is met by none of the single residents studied and fixes no mass (for any λ_s, L10). Two together, a singlet with a vacuum value and one seesaw neutrino, meet both, with y_N = 0.27 ± 0.01 (L11). | numerical (L7, L10, L11, DESSERT P3, P9, P10) |
