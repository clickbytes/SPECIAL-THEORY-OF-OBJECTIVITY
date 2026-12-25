# Review

A self-review of the repository, written so that a reader can see what was checked and what was found. Each finding has a state. Findings are never deleted; a fixed one stays, marked fixed.

## Round 1 (2026-12-07)

Scope: README.md, BRIDGES.md, PLAN.md, TRANSLATION.md and every proposition in `proofs/` against its row. Method: read each statement against the code that proves it and against the other statements; run the suite.

### Coherence

| # | Finding | Severity | State |
|---|---|---|---|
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
|---|---|---|---|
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
- **O6, priced.** The falsifier is one table in the README. A percent-level shift since recombination is ruled out for free and linearly damped fields (N7, N8). It is allowed only for a field that decays invisibly within a window of lifetimes, with a minimum coupling, a tuned universal coupling and a hidden sector (N9 to N11). *Noted (2026-12-25): tuning the universal coupling is not enough; free fall toward the Sun excludes that coupling unless an unspecified hidden sector screens the field (notes at N4 and N10 in [theory.md](theory.md)).*
- **Released.** Every push to `main` whose proofs pass publishes the theory as one document: the pre-release `document-latest` and GitHub Pages. The first fixed version is `v0.1.0`.
- **Weakest points.** Results at the singular ends rest on three potentials, two initial states and a cutoff (the bound of H11 removes the cutoff; H13 shows that a potential-dominated start does not remove the bang's end). N6's sensitivity uses a statistical error; the systematics of the Th/Sr ratio are not yet published. E5's number rests on the crudest evaporation law; its scaling does not (E5b), and a mass-dependent emission coefficient is not treated. The principle's selection rule is not refutable by a null result (Kretschmann). The frame equivalence behind E2 may fail quantum mechanically.

## How to review again

Run `python -m pytest -q`. Read each README row against its function. Check that TRANSLATION.md section 5 still holds after any new proposition. Add a round here with new numbers.
