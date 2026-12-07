# Bridges to established physics

Before the theory derives anything of its own, each of its parts is tied to the established result it stands on. A bridge has four parts: the known framework, the known result re-derived here in our notation, the literature with an honest mark of how far it was read, and what the bridge shows about our own claim.

Marks: **[abstract]** the arXiv abstract page was read by an agent on 2026-12-07 (title, authors, journal, abstract; not the text). **[memory]** recalled, not read: a pointer to what must be read, never a support. Propositions B1 to B7 are in [`proofs/bridges.py`](proofs/bridges.py); S, T and D in the other files of `proofs/`.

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

**(b) That is not yet a principle with content.** The same sentence holds for any gauge theory, and for general covariance it is a known objection (Kretschmann, 1917 **[memory]**; reviewed by Giulini 2007, arXiv:gr-qc/0603087 **[abstract]**, whose abstract speaks of the "difficulties" of defining general covariance and background independence): any theory can be rewritten so that it is invariant. Invariance has content only together with a statement of **which structures are fixed and which are dynamical**. For the theory of objectivity this is the real question, and it is where its own derivations must start: the claim is that *no scale is fixed* (O1, O2), not merely that scale can be relabelled.

**(c) Changes 2 and 5 are one change, not two.** Λ of row 5 has the dimension of a mass (**B6**), and a change of units leaves Λ/v alone only if the renormalisation scale is rescaled with the masses (**B7**). Units with a fixed regulator are not a change of description; they alter the one number, v/Λ, that **S2** shows to be observable. This is the conditional form of the extension of time-matters D3-015 to fields (gap L1), now a proved statement at one loop.

**(d) The theory's refutable core is already in the literature, under another name.** **S2** and **S3** say that a field shifting v/Λ_QCD changes clock ratios and free fall together. Uzan 2011, arXiv:1009.5514 (Living Reviews in Relativity) **[abstract]** states the general fact: a varying constant implies an almost massless field coupled to matter and a violation of the universality of free fall. Damour and Donoghue 2010, arXiv:1007.2792 **[abstract]** give the couplings. So S2 and S3 are *known*; what the theory adds is the reading (this is the only place where "time carried by matter" is observable) and the claim of completeness within the two-origin model.

**(e) Rows 3 and 4 are bridges by analogy only.** B4 and B5 are true, but nothing proved here links the vanishing Hamiltonian of row 3 or the order invariants of row 4 to the trace T. O2 ("duration is accumulated scale breaking") is the statement that would link them, and it is unproved beyond dust.

## 3. Standing of each proposition after the bridges

| Proposition | Novelty |
|---|---|
| B1 to B7, T1 to T3, T5, D1 | known (textbook); re-derived |
| S1, S4 | known (dimensional analysis; time-matters D3-008, ARC-058) |
| S2, S3 | known mechanism (varying-constants and dilaton literature, read as abstracts); the completeness statement is ours and holds only in the two-origin model |
| T4 | known (sequestering), conditional on a premise not derived |
| D3 | reproduces SEED's row E1 |
| D4 | a remark; no search made |

Nothing in this repository is marked *new*.
