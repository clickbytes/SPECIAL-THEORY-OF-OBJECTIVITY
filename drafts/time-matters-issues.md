# Drafts of four issues for clickbytes/time-matters

**Filed on 2026-12-07 as time-matters issues #34, #35, #36 and #37** (in this order; #35 with an update from `proofs/core_numbers.py`). Written on 2026-12-07 from the handover page of the same day, against time-matters at `7dbacb5` (release 0.10.66). Each follows the six parts that `AGENTS.md` asks of an issue. File with `gh issue create` only on the author's word.

Marks used under *What is known*: **[verified]** the arXiv abstract page was read by an agent on 2026-12-07 (title, authors, journal and one sentence of the abstract; not the text); **[memory]** quoted in the conversation from memory and not checked; a claim id means a result of the repository.

---

## 1. D3-015 for quantum fields: is the trace anomaly the obstruction to the unit convention?

Labels: `idea`, `status:proposed`, `d3`

**Core question.** D3-015 shows that for one quantum particle the change of units g → Ω²g, m → m/Ω is exact when the wave equation is conformally covariant, and its note says that "quantum fields are outside the claim" (part (b) of D3-014). The outcome that would change the text of the hypothesis: a proof or a counterexample that the unit convention of D3-001 survives for an interacting quantum field.

**Idea.** Raised by the author in the session of 2026-12-07. A quantum field theory needs a regulator scale. If the change of units transforms the regulator scale together with the masses, it is again a relabelling and nothing observable changes. If the regulator scale is held fixed, the classical symmetry is broken by the trace anomaly, and the breaking acts differently on mass that comes from the Higgs field and on mass that comes from the strong interaction. The proposal is that D3-015 extends to fields exactly under the first reading, and that the second reading is not a change of units at all but a different matter model, as the note of D3-015 already says of the residual at minimal coupling.

**What is known.**
- D3-001, D3-002, D3-014, D3-015 (repository).
- Damour and Donoghue 2010, "Equivalence Principle Violations and Couplings of a Light Dilaton", arXiv:1007.2792, Phys. Rev. D 82, 084033: a light scalar coupled to the anomaly terms gives composition-dependent free fall. **[verified]** as to existence and abstract; the formulas are **[memory]**.
- Damour and Polyakov 1994, "The String Dilaton and a Least Coupling Principle", arXiv:hep-th/9401069, Nucl. Phys. B 423, 532. **[verified]** as to existence.
- That the trace of the energy-momentum tensor is the divergence of the dilatation current (Callan, Coleman and Jackiw 1970) and contains the β-functions: **[memory]**, textbook; to be read before it enters a claim.

**First step.** Literature: Weyl rescaling of a quantum field theory with a fixed regulator against a rescaled one (the "local renormalisation group" literature is the likely place; no reference is known to the session). Then state the proposition for a free massive scalar with a cut-off, where it can be computed in closed form, before any interacting case.

**Execution.**
- [ ] literature verified
- [ ] proposition stated for the free field, with what each outcome means
- [ ] calculation
- [ ] claim (extension of D3-015, or a new claim that names the obstruction)
- [ ] release

**Links.** D3-014, D3-015, `directions/d3-time-and-matter/quantum-units/README.md`. Draft 2 depends on the answer.

---

## 2. An observable difference of scale: the Higgs scale against the QCD scale

Labels: `idea`, `status:proposed`, `d3`, `d1`

**Core question.** D3-008: the assignment of time dilation to matter has observable content only if two kinds of matter have different exponents β_A ≠ β_B. ARC-058: processes share a common time exactly when the matrix of rates has rank one. The outcome that would change the text: a named pair of kinds of matter, a named field, and a bound on β_A − β_B from an existing measurement.

**Idea.** Raised in the session of 2026-12-07. The Standard Model already has two kinds of mass: lepton masses are proportional to the Higgs vacuum value v, and most of a nucleon's mass comes from the strong interaction (the QCD scale). A field that shifts v relative to the QCD scale gives clocks based on the electron mass and clocks based on nuclear mass different exponents. This would give D3-008 a concrete observable form, and it gives ARC-058 a physical candidate for rank two.

**What is known.**
- D3-008, ARC-058, and the free-fall results D1-097 to D1-102 (in a field that scales the gap, red shift is universal and free fall is not).
- MICROSCOPE final result, arXiv:2209.15487, Phys. Rev. Lett. 129, 121102: η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵. **[verified]** from the abstract.
- Bounds on the drift of m_e/m_p from comparisons of optical with hyperfine or molecular clocks: **[memory]** that they exist at a level far below 10⁻¹⁵ per year; no figure is quoted here.
- That about 99 % of the nucleon mass is not from the Higgs field: **[memory]**, textbook.
- The sibling project mass-confusion records the same question from its side as Q-0007 (branch `research/scale-of-v-and-qcd`, not merged).

**First step.** Translate D3-008 into the language of the bounds: express β_A − β_B for (electron-mass clock, nuclear-mass clock) and for (titanium, platinum) in terms of one fractional shift of v against the QCD scale, using Damour and Donoghue read in full. One table; no model of the field yet.

**Execution.**
- [ ] literature verified (Damour and Donoghue in full; the clock bounds with their dates)
- [ ] protocol frozen: which pairs, which bounds, what counts as "no room"
- [ ] table
- [ ] claims
- [ ] release

**Links.** D3-008, ARC-058, D1-097 to D1-102; draft 1; mass-confusion Q-0007 and Q-0002.

---

## 3. "The Theory of Objectivity": five changes of description under principle 3

Labels: `idea`, `needs-author`, `status:proposed`

**Core question.** Principle 3 of HYPOTHESIS.md ("No privileged representation"; new in 0.9: a quantity that changes under an admissible change of description is not a property of the world). The proposal changes the formulation, so it is the author's decision and is recorded as ARC-055 and ARC-050 were: a conjecture in the archive registry, not the Statement.

**Idea.** The author asked on 2026-12-07 for SEED and time-matters to be set beside general relativity and for the result to be stated as one principle. The session proposed:

- *Principle.* A statement is objective exactly when it is invariant under all admissible changes of description at once: (1) coordinates, (2) units or conformal scale (D3), (3) the reference clock (D5), (4) the labelling of a history (D1), (5) the renormalisation scale (SEED).
- *Central object.* The trace of the energy-momentum tensor, read four ways: the rest-energy density of matter (its tick density), the anomaly (the β-functions), the proposed source of the cosmological constant (sequestering), and zero for massless radiation.
- *Postulates O1 to O6* as in section 2.2 of the handover page: two invariant structures (causal, and scale breaking); time as broken scale; two sources of the breaking; a foundation at the Planck scale; a closure; observability only through non-universal breaking.

**What is known.**
- Every ingredient is known physics. What is proposed is the list of five changes of description and the reading of one object four ways. In the terms of ARC-055 this is HRCM-S at most.
- O4 (the Higgs self-coupling and its β-function vanish at the Planck scale) is the condition of Shaposhnikov and Wetterich, arXiv:0912.0208, Phys. Lett. B 683, 196 **[verified]**: "This results in m_H = m_min = 126 GeV, with only a few GeV uncertainty." It is SEED's lead 43 and rows E1, E5 and E14, and is a postulate here.
- O5 uses Kaloper and Padilla, arXiv:1309.6562, Phys. Rev. Lett. 112, 091304 **[verified]** as to existence; the relation Λ = ¼⟨T⟩ is **[memory]**.
- The a-theorem (Komargodski and Schwimmer, arXiv:1107.3987 **[verified]**) is cited for draft 4, not here.
- Not established: that items (4) and (5) are changes of description in the same sense as (1) to (3). A renormalisation scale is a choice within one description of one theory; a relabelling of a history in D1 is a different kind of freedom. If they are not the same kind, the principle is a list and not a principle.

**First step.** A review, not a calculation: for each of the five, say what the group or groupoid of admissible changes is and what its invariants are, and check whether one definition of "admissible" covers all five. The outcome decides whether there is anything to propose.

**Execution.**
- [ ] the review above
- [ ] the author decides: record as an archive conjecture, or drop
- [ ] if recorded: its falsifier, written before any result

**Links.** ARC-055, ARC-050, ARC-044 (a prediction not put in by hand), principle 3; drafts 1, 2 and 4.

---

## 4. The epoch without ticking, and renormalisation-group irreversibility as an arrow

Labels: `idea`, `status:proposed`, `d3`

**Core question.** D3-011 and D3-013: an interval of zero activity leaves the cumulative hazards of every marker unchanged, so a silent interval is invisible unless some response does not vanish at zero activity. ARC-043: find the mechanism of the asymmetry of records. The outcome that would change the text: a physical process that runs unconditionally through an epoch in which matter has no rest mass, or a proof that none is needed.

**Idea.** Raised in the session of 2026-12-07, in two parts that should stay separate.

- *(a) The desert.* Above the electroweak transition the Higgs vacuum value is zero and Standard Model particles have no rest mass, so the Compton clock of matter does not run. The one process that still runs is the change of the temperature scale with the expansion. This is the situation of D3-011 to D3-013 in a physical setting: is the expansion an "unconditional process" in the sense of D3-013, and does it leave a record?
- *(b) An arrow.* The renormalisation-group flow is irreversible (the a-theorem). The proposal is that cosmic cooling along that flow is the arrow ARC-043 asks for.

**What is known.**
- D3-011, D3-012, D3-013, ARC-043.
- Komargodski and Schwimmer, arXiv:1107.3987, JHEP 12 (2011) 099 **[verified]**: "Unitarity of the S-matrix results in a monotonically decreasing function that interpolates between the Euler anomalies".
- The times quoted in the conversation for the radiation era (from t ≈ 2.3 × 10⁻⁷ s/(T/GeV)²) are **[memory]** arithmetic and are not repeated here.
- A caution for (b): the a-theorem orders theories along a change of scale, not states along time. Cooling moves the universe along that order only because it expands; the asymmetry is then inherited from the expansion and its initial condition, which is the standard account and adds no mechanism. The issue should start by trying to defeat (b) on this ground.
- A caution for (a): thermal masses and interactions exist in the symmetric phase; "no ticking" is a statement about rest mass only.

**First step.** For (a): state D3-013's condition for the hot symmetric phase and name the candidate unconditional process, with what it would record. For (b): the one-paragraph argument above, written as a claim to refute; if it stands, (b) closes as *known*.

**Execution.**
- [ ] literature verified
- [ ] (a) stated in the terms of D3-013
- [ ] (b) attacked first
- [ ] claims
- [ ] release

**Links.** D3-011 to D3-013, ARC-043; draft 3.
