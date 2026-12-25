# Proposal: the Jordan and Einstein frames, and the share α of AVED

**A proposal, not a result and not part of the theory.** It is written for the author to accept, change or decline; `docs/theory.md` and the other chapters are untouched. It asks one question that came out of a measurement and records what the literature says about it. **The decision is the author's.** Sources: AVED at commit `e9eb34a` (branch `version/0.11`, iteration I-0011, claims C-0052 to C-0054), the coordination notes `lab/CONCLUSIONS.md` and `physics/ALIGNMENT.md` of clickbytes/clickbytes, and the papers listed in section 5, read on 2026-12-09 at the levels stated there.

## 1. The question

AVED's chain (the V2 valley, its critical scale μ\*, the tilt d ln f/dL = 2/L − c₀, slow roll) leaves one quantity open: the share α of the running of the quartic that the inflaton feels, written as the scale μ = φ/Ω^α (AVED C-0030, C-0040; α = 0 is called the Jordan scale and α = 1 the Einstein scale). The two ends give two branches (AVED, `analysis/v11/compare_output.txt`):

| branch | n_s | r |
| --- | --- | --- |
| α = 0 (Jordan) | 0.9702 to 0.9855 | 0.0256 to 0.0345 |
| α = 1 (Einstein) | 0.9644 to 0.9653 | 0.0040 to 0.0209 |

(central inputs, ξ from 0.03 to 1, both values of c₀.) Combined with DESI, the CMB puts the Einstein branch 2.9 to 3.4 σ away in n_s and allows the Jordan one; without DESI it allows both (AVED C-0053, seven data sets read in the papers). So the data split exactly where the theory has not yet decided. Three questions follow, and a fourth is the one the author has to answer.

1. Is the choice between the two frames one of the theory's changes of description?
2. If so, which inflationary observables are invariant under it, and why do AVED's two branches differ?
3. Is α a physical parameter (a different action), or a leak of convention (the same action with another prescription for the field-dependent scale)?
4. What would the theory have to say to decide α, and which branch would that choose?

A note on the notation: the coordination notes speak of "the theory's group 𝒢". No symbol 𝒢 is defined in `docs/theory.md`, `docs/theory-space.md` or `docs/bridges.md`. What the theory has is five changes of description, each with its own group of changes ([bridges.md](bridges.md), section 1); 𝒢 is used below only as a name for what they generate together.

## 2. Is the choice of frame one of the changes of description?

**Classically, yes: it is change 2 made local.** The theory's table lists *units (a common scale of all masses and lengths)* as change 2, and [bridges.md](bridges.md) gives its group as "positive rescalings of the base units; for fields, Weyl rescalings g → Ω²g". The passage on free fall in [correspondence.md](correspondence.md) already says it: if the variation of mass is the same function for every body, the motion is a geodesic of Ω²g (E2, Dicke 1962), "The gravitational side is then a scalar-tensor theory, whose Jordan and Einstein frames are two descriptions of one theory. In the Einstein frame the units run with position: that is change 2 made local." E2 is proved for the matter action, classically.

**At the level of a quantum effective potential, only together with change 5.** [bridges.md](bridges.md), section 2(c) (proposition B7): a change of units leaves Λ/v alone only if the renormalisation scale is rescaled with the masses, so changes 2 and 5 are one change; "Units with a fixed regulator are not a change of description; they alter the one number, v/Λ, that S2 shows to be observable". Read for fields: a Weyl rescaling is an admissible change of description only when the regulator (the fixed reference scale from which the running of the couplings is measured) is transformed with it. A Weyl rescaling with the regulator held fixed is a different theory in the theory's own terms. The frame discriminant and the one-loop equivalence theorems in section 3 say the same in the language of the path integral.

Two limits. The theory has not shown that its correspondence with GR holds for quantum states of fields (the edge cases in [correspondence.md](correspondence.md), "quantum states of fields"), and E2 is a statement about matter actions, not about an effective potential with a field-dependent Planck mass in the loops.

## 3. What is invariant, and why AVED's branches differ

**Invariant (read, section 5):** all classical predictions of a scalar-tensor theory (Flanagan 2004, abstract); the slow-roll observables r, n_R, n_T and their runnings, in a frame-covariant formulation, provided the end-of-inflation condition is itself made frame-invariant (Burns, Karamitsos and Pilaftsis 2016, abstract and conclusions); the dimensionless ratios in Planck units (Postma and Volponi 2014, abstract and conclusions: "Since the absolute scale cannot be measured, both frames describe the same physics, and are equivalent"). McDonald (2023, abstract) states the consequence for AVED's family: "The classical predictions are the same as for conventional Higgs Inflation. The quantum corrections are dependent upon the conformal frame in which the effective potential is calculated." He generalises the usual two prescriptions to intermediate frames characterised by a parameter α (AVED C-0040 identifies its family with his).

**Not invariant, or not shown (read):**
- Kamenshchik and Steinwachs (2015, abstract, conclusions): the one-loop divergences of the two parametrisations "do not coincide off shell and hence induce an off shell dependence on the parametrization"; they coincide on shell, by a nontrivial cancellation, which they check for a constant background scalar field. They say that for higher loops the equivalence is not under control, and that there are infinitely many other equally valid parametrisations. Ohta (2018, abstract): on-shell equivalence at one loop, in arbitrary dimension.
- Falls and Herrero-Valea (2019, abstract, section V.A, section VI): in the presence of gravity the path-integral measure must depend on the fields if diffeomorphism invariance is kept, so it transforms non-trivially between frames; "the frame where we choose to define the path integral matters, and defining the measure in different frames leads to different Quantum Field Theories". Keeping the same theory in both frames requires a finite one-loop term (the frame discriminant), which amounts to "promote the renormalization scale to be field dependent precisely by a conformal transformation" (their equations 99 and 100, section VI). They add that this is what the literature calls scale-invariant regularisation, and that the two prescriptions I and II correspond to choosing the preferred metric of the measure in the Einstein or in the Jordan frame. They leave open the all-orders case.
- Bezrukov, Rubio and Shaposhnikov (2015, section II, the passage on field independence): "'Field independency' is indeed not a well-defined concept in a scalar-tensor theory like the one at hand and it must be associated with a particular frame"; a field-independent renormalisation point in the Jordan frame leads to a field-dependent one in the Einstein frame, by the factor Ω, "and vice versa" (the symbols were lost in text extraction and the factor is reconstructed); "choosing a particular prescription is equivalent to making some assumptions about the ultraviolet completion of the model".

Whether n_s and r of a one-loop improved potential along a rolling background are among the quantities for which the on-shell equivalence is established is **not shown in the parts read**.

**Why AVED's branches differ.** They share the classical action, and the whole difference is in how the running quartic enters. From AVED's closed form (`analysis/explore/forward.py`, unchanged; run at `e9eb34a` for this table, central inputs, the constant in N corrected as in the seal) the tilt seen by the inflaton is s = (2/L − c₀)·w, with L = ln(μ/μ\*) and w = 1 − α x/(1+x), x = ξφ²/M̄²:

| ξ | α | x at the pivot | L | w | tilt s | n_s | r |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.1 | 0 | 61.65 | 10.98 | 1 | 0.1618 | 0.9779 | 0.0260 |
| 0.1 | 1 | 31.16 | 8.63 | 0.031 | 0.0066 | 0.9650 | 0.0090 |
| 1 | 0 | 346.73 | 11.94 | 1 | 0.1471 | 0.9855 | 0.0289 |
| 1 | 1 | 71.07 | 8.58 | 0.014 | 0.0030 | 0.9653 | 0.0040 |

At α = 1 the scale μ = φ/Ω is almost constant along the trajectory, so the running of the quartic hardly reaches the inflaton (s of 0.003 to 0.007), and the branch is close to plain non-minimally coupled inflation. At α = 0 the scale follows the field, the double zero of the valley (tangency, [proposal-tangency.md](proposal-tangency.md)) shows in the tilt, and n_s and r are larger. That is the effect the frame-discriminant literature describes: a reference scale that is constant in one frame is field-dependent in the other.

## 4. Parameter or leak?

Three readings, in the order of what the sources support.

1. **Not a parameter of the classical action.** The classical predictions are the same at every α (McDonald, abstract). Nothing in the tree-level action has α in it.
2. **A leak of convention, relative to one fixed quantum theory.** If the measure (the preferred frame) is fixed, Falls and Herrero-Valea fix the relation between the renormalisation scales of the two frames to be the conformal factor, so there is no free α: the two ends of AVED's family would then be two computations of one theory with the regulator transformed in one of them and not in the other, and at most one of them is the theory's. This is the reading of the theory's own B7.
3. **A choice of quantum theory (of the measure, or of the ultraviolet completion).** If the frame in which the measure is defined is itself a choice, different choices are different quantum field theories (Falls and Herrero-Valea) and a prescription is an assumption about the completion (Bezrukov, Rubio and Shaposhnikov). Then α labels a quantum theory that the classical action does not fix. It is not a convention, since the observables depend on it, and it is not a parameter of the action either.

What the sources read support is reading 3 as the general situation and reading 2 once a preferred frame is named. Whether an *intermediate* α (McDonald's family, AVED's) has a derivation of its own in terms of a measure is **not shown in the parts read**: Falls and Herrero-Valea have a parameter z of "scheme independence" (their equations 93 to 95) and I did not establish whether it is AVED's α.

**One point that is a computation, not a literature question.** AVED's μ = φ/Ω^α is the point at which the running coupling is read along the trajectory. It is not the regulator. What enters is the logarithm ln(μ/μ\*) = ln(φ/(Ω^α μ\*)), with the same constant μ\* for every α, and Ω² = 1 + x. The masses in the loops are proportional to φ in the Jordan frame and to φ/Ω in the Einstein frame. So the logarithm compares the loop mass with a reference scale that is μ\* Ω^α in the Jordan frame and μ\* Ω^(α−1) in the Einstein frame. **α says how the reference scale depends on Ω: it is constant in the Einstein frame for α = 1, in the Jordan frame for α = 0, and in neither for an intermediate α.** By the theory's B7 only dimensionless ratios count, so the statement to make is about that scale over the effective Planck mass, ρ = (reference scale)/M\_Pl,eff:

| α | ρ along inflation | logarithm, up to a constant | reference scale is constant in |
| --- | --- | --- | --- |
| 1 | μ\*/M̄, constant: it follows the Planck mass | ln(φ/(ΩM̄)) | the Einstein frame |
| 0 | μ\*/(ΩM̄), falling as Ω grows | ln(φ/M̄) | the Jordan frame |

(Algebra from AVED's definition; M̄ is the fixed reduced Planck mass and M\_Pl,eff is ΩM̄ in the Jordan frame and M̄ in the Einstein frame.) A dimensionless ratio does not depend on the system of units, so no choice of units turns one row into the other. If the regulator follows the Planck mass, the logarithm depends on φ/(ΩM̄), and that is α = 1. Since φ/(ΩM̄) tends to the constant ξ^(−1/2) at large x, this is also why the running hardly reaches the inflaton at α = 1 (section 3). The argument assumes that the loop masses are proportional to φ.

A related point in the theory: its note of 2026-12-25 says that the text does not fix c = d ln(Λ\_QCD/M\_Pl)/du. Whether a scale made by the running follows the Planck mass is the same kind of choice, asked here along the inflaton; this proposal does not fix c and does not conflict with that note or with the notes of the same date at N4, N10 and N12.

## 5. What was read, and how far

Marks as in [bridges.md](bridges.md). All on 2026-12-09, from the arXiv PDFs, text extracted; two-column layout garbled tables and some equations, so quotations are from running text.

| paper | read |
| --- | --- |
| Flanagan 2004, gr-qc/0403063, "The conformal frame freedom in theories of gravitation" | abstract and introduction |
| Postma and Volponi 2014, arXiv:1407.6874, "Equivalence of the Einstein and Jordan frames" | abstract, introduction, conclusions |
| Kamenshchik and Steinwachs 2015, arXiv:1408.5769, "Question of quantum equivalence between Jordan frame and Einstein frame" | abstract, beginning of the introduction, conclusion |
| Bezrukov, Rubio and Shaposhnikov 2015, arXiv:1412.3811, "Living beyond the edge: Higgs inflation and vacuum metastability" | abstract and the passage of section II on prescriptions; the table of prescriptions lost its cells in extraction; appendices not read |
| Burns, Karamitsos and Pilaftsis 2016, arXiv:1603.03730, "Frame-covariant formulation of inflation in scalar-curvature theories" | abstract and conclusions |
| Karamitsos and Pilaftsis 2018, arXiv:1706.07011, "Frame covariant nonminimal multifield inflation" | abstract only |
| Ohta 2018, arXiv:1712.05175, "Quantum equivalence of f(R) gravity and scalar-tensor theories in the Jordan and Einstein frames" | abstract and the start of the introduction |
| Falls and Herrero-Valea 2019, arXiv:1812.08187, "Frame (in)equivalence in quantum field theory and cosmology" | abstract, section V.A, section VI (discussion); sections II to IV not read |
| McDonald 2023, arXiv:2305.16208, "Higgs inflation via a metastable Standard Model potential, generalised renormalisation frame prescriptions and predictions for primordial gravitational waves" | abstract here; the definition of the α-frames in AVED's source S-0025, from its LaTeX |
| Shaposhnikov and Zenhäusern 2008, arXiv:0809.3406, "Quantum scale invariance, cosmological constant and hierarchy problem" | abstract and introduction, as the origin of the scale-invariant regularisation Falls and Herrero-Valea refer to |

Not read, and relevant: the sections of Falls and Herrero-Valea that derive the frame discriminant; the literature on whether the frame dependence of the Higgs-inflation prediction survives two loops; the primary Higgs-inflation papers that introduced prescriptions I and II. One identifier recalled from memory (for the paper of Burns, Karamitsos and Pilaftsis) was wrong and was caught by checking it against arXiv; every identifier above was checked there.

## 6. What the theory would have to say to decide α

The sources say that the classical action does not fix α, and that the quantum theory does through the measure or the regulator. So the theory would need to say one of the following, in a form that AVED can compute with.

- **A. The regulator carries no absolute scale.** State B7 as a rule for fields: the reference scale of the renormalisation is a function of the dynamical fields and of the metric only, and under any Weyl rescaling it transforms with the masses. Then only ρ = (reference scale)/M\_Pl,eff is meaningful and the theory must say how it behaves along inflation: constant (scale-invariant regularisation, Shaposhnikov and Zenhäusern; Falls and Herrero-Valea section V.A), which is α = 1, or something else with a reason (ρ falling as 1/Ω is α = 0).
- **B. A preferred frame for the measure, or the statement that there is none.** Falls and Herrero-Valea say that the measures of the two frames can be taken equivalent only if the quantisation in one of the frames is non-standard (section VI). The theory's rule is invariance under change 2, so it would have to say whether it accepts that non-standard quantisation (and then A follows) or names a frame (the Einstein frame gives α = 1, the Jordan frame α = 0).

The system of units in which the running is quoted is not a further thing to decide: it cannot change α (section 4).

**Which branch that would choose.** Under A with ρ constant the branch is **α = 1, the Einstein branch**: n_s from 0.9644 to 0.9653, r from 0.004 to 0.021. It is the branch that AVED I-0011 finds 2.9 to 3.4 σ from the CMB with DESI and within 1.5 σ of the CMB without it. It is also the branch in which the running of the quartic is suppressed by the factor w of 0.014 to 0.031 (section 3), so the tangency form that [proposal-tangency.md](proposal-tangency.md) said the sky measures at α = 0 would be nearly absent from n_s and r there; how much of it is left was not computed. If A is declined and the regulator is taken as a fixed absolute scale, B7 says the frame change is not a change of description, α is then a genuine choice of quantum theory (reading 3) and the data decide it, not the theory.

## 7. What the author decides

Whether the theory states A (and in which form) or B; whether α is to be read as a choice of quantum theory (reading 3) and measured, or fixed by the theory. An earlier version of section 4 asked AVED to check the units of its μ (AVED Q-0020 holds that question); α does not depend on them. Nothing here changes the theory, AVED's seal, or any claim.

*Revised 2026-12-25: the second half of section 4 and the parts of sections 2, 3, 6 and 7 that rested on it. The earlier text let the units of μ decide α; a dimensionless ratio cannot depend on units, and α says how the reference scale depends on Ω. McDonald's paper is now dated 2023 throughout.*
