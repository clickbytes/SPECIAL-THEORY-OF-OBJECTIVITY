# Plan

The order of work, set on 2026-12-07 at the author's direction: **first bridges to established subjects, then derivations of our own.** One step is one branch `research/<topic>`; a step ends with propositions in `proofs/`, a row in the README, and this file updated with what the step opened.

## Done

| Step | Branch | Outcome |
|---|---|---|
| 0. Statement and first proofs | `main` | the principle, O1 to O6, propositions S, T, D |
| 1. Bridges for the five changes of description | `research/bridges` | B1 to B7; the five share one shape (a group and its orbits); changes 2 and 5 are one change; S2 and S3 are known physics; invariance alone has no content (see [BRIDGES.md](BRIDGES.md)) |

| 2. Numbers for the core | `research/core-numbers` | N1 to N5: our f_A − f_B is Damour–Donoghue's charge difference (gate 0.2 %); MICROSCOPE bounds d ln(v/Λ)/dU < 2.5 × 10⁻¹²; a few-percent shift at recombination must fall by > 3,000 by z ≈ 4 and needs its universal coupling tuned to ~10⁻⁷. The fork's first row is taken: a window remains, at a stated price |

## Next: bridges still missing

Each is a reading first, then a re-derivation. None needs a new instrument.

| # | Bridge | From | To (established) | First step | Decides |
|---|---|---|---|---|---|
| ~~2~~ | ~~Numbers for the core~~ (done) | S2, S3 | equivalence-principle and clock bounds | read Damour and Donoghue 2010 and Uzan 2011 in full; write f_X for titanium, platinum, and for the clock pairs actually compared; put the MICROSCOPE bound and the clock bounds into S2 and S3 | a numerical bound on the variation and the gradient of v/Λ_QCD. The same table closes mass-confusion's first iteration (Q-0002 with Q-0007) |
| 3 | **Fixed against dynamical structure** | point (b) of BRIDGES.md | general covariance and background independence (Giulini 2007 in full; Anderson's absolute objects) | list every structure the theory uses and mark it fixed or dynamical; state "no scale is fixed" as a condition on that list | whether the principle has content, and what form its own derivations must take |
| ~~4~~ | ~~The trace beyond classical fields~~ (done at one loop, A1 to A3) | T2, B6, B7 | the trace anomaly (the trace contains the β-functions) | read one textbook derivation; re-derive for QCD at one loop that the trace of the gluon field is proportional to β(g) F²; connect to Λ of B6 | the quantum half of O3, and time-matters D3-015 for fields |
| ~~5~~ | ~~Duration as accumulated scale breaking~~ (done for classical point matter, P1 to P3) | O2, T1, B4 | proper time of a massive particle; the Compton clock | for a gas of free particles show that the integral of −T along the flow counts Compton ticks, including pressure; find where it fails | whether O2 is a theorem, a definition, or false |
| 6 | **The closure premise** | T4 | vacuum energy sequestering (Kaloper and Padilla 2014 in full) | find what ⟨R⟩ = 0 follows from there and whether the averages exist in a universe that expands for ever | whether O5 stays a postulate |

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
