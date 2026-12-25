# Plan

The order of work, set on 2026-12-07 at the author's direction: **first bridges to established subjects, then derivations of our own.** One step is one branch `research/<topic>`; a step ends with propositions in `proofs/`, a row in the README, and this file updated with what the step opened.

## Done

| Step | Branch | Outcome |
|---|---|---|
| 0. Statement and first proofs | `main` | the principle, O1 to O6, propositions S, T, D |
| 1. Bridges for the five changes of description | `research/bridges` | B1 to B7; the five share one shape (a group and its orbits); changes 2 and 5 are one change; S2 and S3 are known physics; invariance alone has no content (see [bridges.md](bridges.md)) |
| 2. Numbers for the core | `research/core-numbers` | N1 to N5: our f_A − f_B is Damour–Donoghue's charge difference (gate 0.2 %); MICROSCOPE bounds d ln(v/Λ)/dU < 2.5 × 10⁻¹²; a few-percent shift at recombination must fall by > 3,000 by z ≈ 4 and needs its universal coupling tuned to ~10⁻⁷ (3 × 10⁻⁸ in N4 as it stands; noted 2026-12-25). The fork's first row is taken: a window remains, at a stated price. *Noted (2026-12-25): for a linear, long-range, unscreened field this window is closed by free fall toward the Sun (notes at N4 and N10 in [theory.md](theory.md)).* |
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
| 17. Translation Einstein ↔ objectivity | `research/translation`, `research/translation-general` | E1, E1b, E2 to E4 and [correspondence.md](correspondence.md): dictionary, where it is exact (constant scale ratios, Λ measured), where the theories differ (O6, the global O5), and the edge cases where it stops (singularities, Planck regime, quantum states, bound clocks, horizons) |
| 18. Review | `research/review-r13-r16`, `main` | [review.md](review.md) rounds 1 and 2: 16 findings, an automatic README-to-proofs check; H10 widened in mass |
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
|---|---|---|---|---|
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

The ladder became one path through a hypercube (1/c, G, ħ, ε): chapter [theory-space.md](theory-space.md), propositions L1 to L6, three figures. Still open from the ladder: the hypothesis map (step 4) and time across the ladder against clock precision (step 5); a tag v0.2.0 after both.

## Next (prepared 2026-12-08): the ladder of correspondences

**The question (the author's, 2026-12-08).** Is the relation between Einstein and objectivity one step of a chain, like Newton and Einstein? Are there four theories, is one missing, and can time be carried freely between all of them?

**The working hypothesis, stated before any computation.** The chain has four levels, and the one that is easy to miss is special relativity, between Newton and general relativity. Each level removes one absolute structure. In the language of Anderson and Friedman, already used for F1 to F3:

| Level | What is still absolute | What becomes a field or a choice | Correspondence limit back to the level below | Time at this level |
|---|---|---|---|---|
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

1. **Two decisions for the author.** (a) The form of O5 ([decision-o5.md](decision-o5.md)). (b) Whether the theory states that the shift of v/Λ_QCD since recombination is below about 2 × 10⁻⁶ unless a hidden sector decays the field (N7 to N11). **Corrected 2026-12-16 (SIRA M179):** the statement holds for a coupling linear in the field; for a quadratic coupling N12 allows a shift of 10⁻² at recombination past the clock and quasar bounds, with no decay, for m between 9·10⁻³⁰ and 5·10⁻²⁹ eV (the equivalence-principle bound is not yet shown to hold, SIRA M187), so the proposal should say "linear coupling". Nothing below waits on them. *Noted (2026-12-25): computed since (row N12 of [theory.md](theory.md), third note): C of at least about 0.7 to 1.2, free fall is passed only for part of the unknown phases, and the shift at nucleosynthesis is larger than at recombination.*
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

1. **R12, the author's choice.** *Done as [decision-o5.md](decision-o5.md) (2026-12-07): the page is written and the decision waits on the author.* Present the fork of C5 as a one-page decision: global (refutable: closed space, a collapse, a bound on Λ_res) against local (a cancellation without a prediction). Nothing below depends on the answer, except that 3 matters only for the global form.
2. **O6 as the theory's experiment.** *The table is in the README under "What the proofs change" (2026-12-07). Done as N6 (2026-12-07): the expectation holds; the nuclear clock passes N5 after a repeat about 3 years later at the 2024 precision, and by a factor of 38 at 10⁻¹⁵, where α becomes the limit. (With N5 as corrected on 2026-12-25: about 2.4 years and a factor of 47; both rest on the superseded K_q and K_α, see N6.)* Write the falsifier as one table with next-generation numbers. With fixed Yukawa couplings, m_q/Λ_QCD ∝ v/Λ_QCD, so a clock sensitive to m_q/Λ_QCD measures our number directly. Found by one search on 2026-12-07, not yet read: the ²²⁹Th nuclear clock's enhancement for α is K ≈ −0.82 × 10⁴ (Fadeev, Berengut, Flambaum 2020, arXiv:2007.00408) or 5900(2300) (Beeks et al., arXiv:2407.17300). Its sensitivity to m_q/Λ_QCD is predicted to be enhanced (Flambaum), but no number was found. Read on 2026-12-07 (HTML v2, body): Caputo, Gazit, Hammer, Kopp, Paz, Perez and Springmann, arXiv:2407.17526, Phys. Rev. C 112, L031302 (2025). They give K_em ≳ 10⁴ (halo model) and, for the strong coupling, K_s ~ β K_em with β of order one (their eq. 4). They give **no coefficient for m_q/Λ_QCD**, and they state that the nuclear model is the main uncertainty. So the expectation below is not yet supported. A change of α_s at a fixed high scale moves Λ_QCD, so K_s bears on Λ_QCD/M_Pl rather than on v/Λ_QCD directly. Next to read: Flambaum's papers that give the X_q = m_q/Λ_QCD coefficient. One search found two values, from search summaries only and not yet read: K_q ≈ 1.5 × 10⁵ (Flambaum and Wiringa 2008, arXiv:0807.4943, computed before the transition energy was revised to about 8 eV) and K_q ≈ 10⁴ (Fadeev, Berengut and Flambaum 2021, arXiv:2112.13195, with δf/f = K_q δm_q/m_q). With fixed Yukawa couplings, δ ln X_q = δ ln(v/Λ_QCD), so K_q is the coefficient O6 needs. **Read on 2026-12-07** (HTML v1, in full): Fadeev, Berengut and Flambaum, arXiv:2112.13195 (DOI 10.1103/PhysRevC.105.L051303, not opened). Their eq. (5) is δf/f = K_q δm_q/m_q with m_q measured in units of Λ_QCD, i.e. K_q is the coefficient of δ ln X_q. Table 1, ²²⁹Th 8 eV: K_q = −1.19 × 10⁴ (13 % experimental; about 25 % from the constant-density ansatz). So at equal fractional precision a ²²⁹Th clock bounds d ln(v/Λ_QCD)/dt about 10⁴ times more tightly than an atomic clock with K of order one. The bound itself depends on the drift a ²²⁹Th clock comparison achieves, which is not assumed here. The α term (K_α = −0.82 × 10⁴) enters the same frequency, so a ²²⁹Th result constrains the combination K_α δ ln α + K_q δ ln X_q. Separating the two needs a second clock. Expected outcome, written before reading (kept as written): the nuclear clock's sensitivity to v/Λ_QCD is enhanced by a large factor, as for α, so its bound on d ln(v/Λ)/dt could pass N5's 8.4 × 10⁻¹⁷ per year. The bound for MICROSCOPE's successors is to be looked up, not assumed.
3. **The singular ends from physics.** *Done for one model as H12 (2026-12-07): an effective bounce is a cutoff at 4ρ_c, and the bound of H11 survives.* Open: an asymptotically safe end; whether a single-cycle bounce is natural.
4. **A dynamics of v/Λ_QCD** priced by N4. *First case done as N7 (2026-12-07): a free massive field is excluded as the carrier of any shift since recombination above about 2 × 10⁻⁶. Second case done as N8: linear damping (Hubble friction or the Damour–Nordtvedt attractor) does not stop a field fast enough to allow a shift of 10⁻² (it needs p ≥ 1.29 at ω₀ = H₀). The expectation, that N4's tuned coupling would be the price, was incomplete: the price is also a dissipation channel. Third case done as N9: a decaying field is allowed if its lifetime lies between about 0.37 Myr and 0.8 Gyr. Fourth case done as N10: the products are allowed if d > 0.026, and then N4 asks for a cancellation to about 4 × 10⁻⁸. N11: a field decaying through gravity falls short by about 100 orders of magnitude. **Proposed to the author:** the theory should state that the shift of v/Λ_QCD since recombination is below about 2 × 10⁻⁶, unless a hidden sector supplies the decay. That makes a percent-level CMB shift a test of the theory, not a tunable effect.* **Corrected 2026-12-16 (SIRA M179, row N12):** this holds for a linear coupling only; a coupling quadratic in the field (the axi-Higgs model, Fung et al. 2021) falls as a⁻³, oscillates at 2m and passes N5 and the quasar bound for m between 9·10⁻³⁰ and 5·10⁻²⁹ eV, with no decay (not yet shown to pass the equivalence-principle bound; V185). *Noted (2026-12-25): for a linear, long-range, unscreened field this window is closed by free fall toward the Sun (notes at N4 and N10 in [theory.md](theory.md)).*


0. **The fork of C5 is the first open choice of the theory.** Proposed to the owner, not adopted: "O5 is taken in its global form (ΔΛ = 0)". That makes the theory refutable by a measured k ≤ 0 or by a dark energy still constant at the turnaround. The local form makes O5 a cancellation without a prediction.
- **From the translation:** (a) horizons: done as E5, E5b, E5c (the lifetime in ticks, any emission law, the lifetime as entropy squared); still open, the microscopic origin of the entropy and the interior; (b) done as E1c; (c) the frame equivalence behind E2 is Dicke 1962 (Faraoni and Nadeau 2007, sections 1, 3.1 and the start of 3.2 read); the rest of that paper is not read.

1. **Which average.** *Done as C6 (2026-12-07). The expectation is half right. The 4-volume average is objective, as expected. The cell-wise mean is not, unless the cells are weighted by their 4-volumes, and then it is the same average. So the principle does decide: the averaging is fixed. What remains is physics: which history, homogeneous or inhomogeneous, and whether the constraint is global or per cell.* The sign of the residual Λ depends on whether ⟨T⟩ is taken over the homogeneous background (negative: Avelino; our C3) or over isolated collapsing cells (positive Ω_Λ = 0.704: Lombriser). Test both against the principle: is the cell partition a change of description (then it may not matter, and the two must agree) or a physical structure (then the principle has to say which is objective)? Expected outcome, written before the work: the 4-volume average of a scalar is invariant under all five changes; the cell-wise one is too, provided the cells are defined by the dynamics (bound or not), so the principle does not decide, and the choice is physics, not description.
2. **A transient dark energy in H3.** The curvature comparison is done as H8, under an assumption about the transient. The obvious candidate, KP 2014's linear quintessence, is disfavoured in the global version (H9, corrected). Avelino 2014 (sec. III.B, read) shows that its kinetic energy grows as a⁻⁶ towards the crunch, w → 1, and Λ becomes infinite without a cutoff (with KP's Planck cutoff, large: H9). Next: which transients avoid kinetic domination at the crunch fast enough to keep ⟨T⟩ finite. A scalar whose kinetic energy dominates at the crunch makes ⟨ρa³⟩ diverge like ∫dt/t. A candidate allowed class is a transient that decays into dust or radiation before the turnaround. Add a component with w > 1/3 near turnaround (Avelino: Λ > 0 there) or a quintessence, and ask what fraction is needed for today's acceleration. Then compare the curvature with Planck 2018 with BAO, Ω_K = 0.0007 ± 0.0019 (1σ, as quoted in secondary sources; read the Planck paper itself before use).
3. **Done (2026-12-07): Lombriser's framework sits on the free side of the C5 fork.** D'Amico et al. 2017 (their eqs. 15, 16) show that a theory whose Λ counterterm is an integration constant must be retuned at every loop order. Lombriser (2019, read in full) states that the one-loop residual of his eq. (7) has "no guarantee" of radiative stability. To fix that he adds a classical counterterm, his eq. (8), and is left with "a free classical cosmological constant that is radiatively stable and determined by measurement". That is the analogue of ΔΛ. So his positive cell-wise Λ belongs to the branch where Λ is not predicted. Under the global choice (ΔΛ = 0), the sign of the residual Λ stays negative for ordinary matter (C3, H7).
4. **Prior art still unread** (KP 2014, arXiv:1406.0711, now read in full: it holds the sign rule w ≷ 1/3 and the need for compact space; H5 contradicts its k ≤ 0 existence sentence): Kaloper, Padilla, Stefanyszyn and Zahariade 2016 (arXiv:1505.01492), Kaloper, Padilla and Stefanyszyn 2016 (arXiv:1604.04000). Needed before G3 and the Compton-phase reading of C3 may be called ours.
5. **H10 widened**: done in mass (m = 0.3 to 10: only a light field makes the residual positive) and in the cutoff (H11: a cutoff-independent bound). The bang is already inside H10, whose history is integrated backwards to the bang with kinetic domination there too. Quartic and exponential (λ = 1) done, both tested. A second initial state (φ₀ = 0.6) done, tested. Still open: an inflaton that starts potential-dominated, as Kaloper and Padilla assume.
6. **A dynamics of v/Λ_QCD** priced by N4, the one remaining demand of the selection rule (G3). *Noted (2026-12-25): for a linear, long-range, unscreened field N4's price cannot be paid (note at N4 in [theory.md](theory.md)).*

## Next: bridges still missing

Each is a reading first, then a re-derivation. None needs a new instrument.

| # | Bridge | From | To (established) | First step | Decides |
|---|---|---|---|---|---|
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
|---|---|
| one fixed scale, M_Pl | derive: the dynamics of v/Λ consistent with N4's tuning, as the first result of our own (*noted 2026-12-25: excluded for a linear, long-range, unscreened field, see N4*) |
| a second fixed scale | restate the principle with a named exception, then return to the derivations |
| no workable definition of absolute object | the principle stays a heuristic; the theory is O6 plus O2 plus O3, which are proved |

## Then: derivations of our own

These wait for the bridges, because each needs one of them as its ground.

| Derivation | Needs | What would make it a result |
|---|---|---|
| A refutable statement of the theory: the allowed window for a non-universal scale breaking, epoch by epoch | bridge 2 (done: the window is N5's table) | **next**: write it as the theory's falsifier in the README; a scale shift seen in free fall above 2.5 × 10⁻¹² per unit potential, or a recombination shift without the switch-off, ends O6 as stated |
| "No scale is fixed" as a selection rule on field content | bridge 3, bridge 4 | it excludes something that is otherwise allowed |
| A third condition beside F1 and F2 (D4 shows two are not enough) | bridge 4, DESSERT's validated instrument | a prediction sealed before the measurement |
| Common time as rank one, with its breaking computed from field content | S4, bridge 2 | the size of the rank-two part for known matter |

## The fork after bridge 2

| If | Then | Why |
|---|---|---|
| the bounds leave a window for a varying v/Λ_QCD | derive the refutable statement first | it is the only place the theory touches a measurement |
| the bounds close every window | bridge 3 next | the theory then has content only as a statement about structure, and that must be settled |
| Damour and Donoghue show the two-origin model is too crude (a third origin of mass matters: electromagnetic or quark-mass terms) | extend `proofs/scale.py` to n origins before anything else | S2's "one number" becomes n − 1 numbers |

## Rules of a step

Read first; write the expected outcome before computing; a proposition is a function that fails when the statement is false; novelty is `known` unless a described search says otherwise; what failed is kept.

## Update 2026-12-16 (SIRA wave 10: K173, S166, M179, M180, R178)

- **N8 corrected, N12 added.** The conclusion that a shift of 10⁻² needs a decay holds for a linear coupling only. A quadratic coupling (`proofs/quadratic_field.py`, 16 tests; the model is the axi-Higgs model of Fung et al. 2021 and Luu 2022) passes the clock drift bound (N5) and the quasar bound for m between 9·10⁻³⁰ and 5·10⁻²⁹ eV, with C ≥ 0.25, and needs no decay. The onset factor of a free field is 3/2 (QF6), not a free parameter: the first version of this paragraph gave 4·10⁻³⁰ to 10⁻²⁸ eV from the sudden-switch range ξ = 1 to 3, which the independent review SIRA V185 (F1) corrected. **Not shown:** that the field passes the equivalence-principle bound (the reviewer's estimate puts it 3 to 6 times over, uncertain by a factor of a few; SIRA M187), so "passes all tests" is not claimed. N9 to N11 hold for a linear coupling. *Noted (2026-12-25): computed since (row N12 of [theory.md](theory.md), third note): C of at least about 0.7 to 1.2, free fall is passed only for part of the unknown phases, and the shift at nucleosynthesis is larger than at recombination.*
- **L15 depends on the source charge (S166).** M_\* > 9·10⁵ M_Pl holds for unit source charge; for a consistent Higgs-only coupling it is 2.5·10⁵, and a pure trace coupling is bounded only through γ (M_\* ≥ 400 M_Pl). Which coupling the theory means is the author's reading (open).
- **Electron or Higgs (M180).** A frozen quadratic field gives the same shift at BBN and at recombination. The BBN window for v (−0.48 to +0.86 %) and the recombination fits for m_e (+0.6 to +1.2 %) differ by 0.5 to 1.1σ; the comparison with the DESI likelihood inside the BBN code has not been made. The ²²⁹Th/⁸⁷Sr ratio responds with K_q = −1.19·10⁴ to a vev field and with no enhancement to an electron-only field; the window predicts a ratio drift of 1.4·10⁻¹³ to 10⁻¹² per year, 3.9 to 27 times below the Ooi trend bound (own reading of a figure, SIRA B109); about 12 to 17 months of that series would reach the window top (own estimate; the 10-month series of arXiv:2602.16804 gives a 2σ trend bound 1.4 to 2.3 times above it, SIRA R186). *Noted 2026-12-25: the upper end 10⁻¹² and the ratio 3.9 used the old clock bound; with 1.04 × 10⁻¹⁶ they are 1.2·10⁻¹² and 3.2. The lower end does not depend on the clock bound: 1.4·10⁻¹³ (ratio 27) is the sudden switch ξ = 1; the free field ξ = 3/2 gives 2.2·10⁻¹³ (ratio 18). The months and the 1.4 to 2.3 used the old top and were not recomputed; a higher top needs fewer months.* *Noted (2026-12-25): the shift at nucleosynthesis is not the same as at recombination; electron-positron annihilation moves the field (note at N12 in [theory.md](theory.md)).*
- **The global form against the crossing (K173).** The data do not require w to cross −1 at 3σ, but non-parametric reconstructions also cross near z ≈ 0.5. The flat non-crossing fits are 4 to 15 in χ² behind CPL; a varying electron mass closes most of the thawing gap (Smith et al. 2025); the curved thawing fits that match CPL appear to use open curvature, the sign the global form forbids (Figure 5 of Dinda and Maartens gives a positive initial curvature, which converts to Ω_K0 ≈ +3.4·10⁻³, open, about 2σ: our conversion, SIRA D184). Details: [`decision-o5.md`](decision-o5.md).
- **Open:** the large fit with a varying electron mass (SIRA M181) needs a Boltzmann code with a mass switch; read arXiv:2602.16804 and the Nature version of Ooi et al. first; the author's K0 (global or local O5) and the reading of L15.


- **Closed-space fit (SIRA K177, [closed-fit.md](closed-fit.md), `analysis/closed_fit.py`, 15 tests).** With Ω_K ≤ 0 every closed fit sits at the boundary Ω_K = 0 (closed equals flat); freed, Ω_K goes open (about +1 to +2.4·10⁻³) in 11 of 12 fits. The cost of the minimal global form (step-down) against CPL is 3.6, 4.2, 4.8 with the repository's flat CMB block, but 0.5, 1.2, 1.1 with the curved block of Chen, Huang and Wang (Table 1, "ΛCDM + Ω_k"); the registered prediction (cost ≥ 3 on all samples) held in the first and failed in the second, so the verdict depends on the CMB prior, and a full curved CMB likelihood is needed to settle it. Not done: the last Λ_res rows, a scalar-field thawing fit (CPL with w ≥ −1 was used).
