# Objectivity: the Special Theory of Objectivity

[![proofs](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/actions/workflows/ci.yml/badge.svg)](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/actions/workflows/ci.yml)
[![document](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/actions/workflows/document.yml/badge.svg)](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/actions/workflows/document.yml)
[![release](https://img.shields.io/github/v/release/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY?label=release)](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/releases/latest)

**How far is the thesis? (hypothetical)**

![Hypothetical progress toward completing the thesis, one bar per branch of the plan tree, redrawn on every build from docs/progress.json](docs/figures/thesis-progress.svg)

The bar counts the leaves of the [plan tree](docs/plan.md): done, partly done, can start now, waits for a full text, the author's decision, needs an outside party. It is **hypothetical**: every leaf weighs the same and "partly done" counts half, which is our choice, not a measurement. The bar is redrawn from [`docs/progress.json`](docs/progress.json) on every build and committed back to `main` by the workflow. A leaf backed by a proof turns itself green when that proof is merged and passes; the others are moved by hand.

**Status: a proposal, not a confirmed theory.** Unpublished and not peer reviewed. Every ingredient is known physics. What is proposed is how the pieces fit together, plus one optional hypothesis that can be left out: ΔΛ = 0, which needs a closed universe. This repository states the proposal, proves what can be proved, and says of everything else whether it is imported, postulated or open.

**Read it as one document:** [HTML](https://clickbytes.github.io/SPECIAL-THEORY-OF-OBJECTIVITY/) · [PDF](https://clickbytes.github.io/SPECIAL-THEORY-OF-OBJECTIVITY/objectivity.pdf) · [all releases](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/releases). The document is rebuilt from [`docs/`](docs/) on every push to `main`, after the proofs pass.

Author: Paweł Potępa (clickbytes).

## The idea

> A statement about the world is **objective** exactly when it stays the same under every admissible change of description at once.

Earlier statements of this idea for one change at a time: Klein (1872, and his 1910 proposal to call relativity "Invariantentheorie"), Minkowski (1908, the "postulate of the absolute world"), Weyl (1918; *Symmetry*, 1952) and Nozick (2001). They are listed with their reading levels in [`CONTRIBUTORS.md`](CONTRIBUTORS.md), section 2; most are recalled, not yet read.

Einstein's relativity is this principle for one change of description, the change of coordinates. The proposal is that five changes belong together:

| # | Change of description | What stays the same |
|:-:|---|---|
| 1 | coordinates | intervals, causal order |
| 2 | units (a common scale of all masses and lengths) | ratios of masses, of rates, of lengths |
| 3 | the reference clock | ratios of rates between processes |
| 4 | the labelling of a history | the order of records |
| 5 | the renormalisation scale | physical amplitudes; the flow itself |

Read as a selection rule: **an objective theory contains no absolute structure except the causal class.** General relativity is this theory with changes 2 to 5 frozen. The theory departs from it in one observable (a composition-dependent drift of v/Λ_QCD, "O6"), which current experiments bound and a ²²⁹Th nuclear clock is expected to test. Its closure for Λ is taken in the local form, with the global form as an optional hypothesis ([O5](docs/decision-o5.md)).

![The principle, its five changes, general relativity inside it, and where the correspondence stops](docs/figures/correspondence-map.svg)

## Einstein ↔ Objectivity at a glance

Every row is proved in [`proofs/`](proofs/) unless its status says otherwise. The relation is a **correspondence**, as between Newton and Einstein: general relativity is the sector of objectivity in which changes 2 to 5 are frozen (E7), and outside it the two differ or are both silent. The full dictionary is [docs/correspondence.md](docs/correspondence.md).

| General relativity | Objectivity | Status | Ids |
|---|---|---|---|
| physical = independent of coordinates | objective = independent of all five changes of description | definition | |
| constants G, Λ, masses | only dimensionless ratios are objective; a common change of units maps solutions to solutions | ✅ exact | E1, E1b, E1c |
| the metric g | its causal class plus one scale, which carries no local content | ✅ exact | F1, F2 |
| free fall on geodesics | free fall a = −c²∇ln m; a universal m(x) is a change of metric (Dicke) | ✅ exact | S3, E2 |
| the equivalence principle | every scale ratio between kinds of matter is constant | ≠ differs: O6 allows a drift, now bounded | S2, N2 to N11 |
| proper time τ | accumulated scale breaking, ∫(−T)d⁴x = Σmτ = ħΦ | ✅ exact (classical point matter) | P1, P2, E3 |
| null curves have no proper time | a massless particle adds nothing to the trace | ✅ exact | P3, T1, T3 |
| light bending, Shapiro delay (γ = 1) | light reads the optical geometry, matter the rate field; a universal scale share f gives γ = 1 − 2f, Cassini: f ≤ 1.25 × 10⁻⁵ | ✅ exact, one measured input | E8, E8b |
| space and time | time (the rate N) is carried by matter; space keeps the optical geometry, which fixes the causal order with no clock and is curved by matter, 32π(1 − f)Gρ/c² | ✅ exact (weak field) | E8c |
| photon sphere 3M, innermost stable orbit 6M | the photon sphere belongs to the optical geometry alone; the innermost stable orbit needs the rate field (the rest-mass term of matter) | ✅ exact (Schwarzschild exterior) | E8d |
| cosmological redshift | light sees flat space; 1 + z is the ratio of the scale of matter at observation and emission (expansion or growing masses: one number) | ✅ exact (flat FRW) | E11 |
| g₀₀ inside a static star | the rate ratio inside matter follows from P and ε alone; across vacuum only geometry reads it; in a cold star the clock rate is the inverse energy per particle | ✅ exact | E9, E9b |
| a clock measures proper time | a bound clock reads its whole mass, binding included | ✅ exact (stationary, isolated; Dirac–Coulomb; without self-gravity: then the trace integral is Mc² − 6∫PN dV, E10) | E6, E6b, E6c, E6d; E10 |
| Λ, a constant | Λ = κ⟨T⟩/4 + ΔΛ: GR is the local form; the global form adds ΔΛ = 0 | local form taken; global optional (O5) | C5, E4 |
| spatial curvature, free | closed space required, in the global form | ≠ differs (global form only) | H5, H6, H8 |
| G, v, Λ_QCD: constants | the ratios v/M_Pl and Λ_QCD/M_Pl, frozen in GR | ✅ GR = the frozen sector | E7, F3 |
| Hawking lifetime ∝ M³ | a pure number of the hole's own ticks, S²/(64π²g) | ✅ exact (given the imported loss law) | E5, E5b, E5c |
| coordinate time in cosmology | a label of the history (change 4) | 📥 imported | time-matters D1, D5 |
| — (no renormalisation scale in GR) | change 5: what moves with the regulator is not objective | ✅ exact | B6, B7 |

[A moving calorimeter and E6](docs/moving-calorimeter.md) covers finite intervals, a counterexample to instantaneous monotonicity and 13 reproducible checks.

## Beyond the correspondence (yet)

What of relativity, and of the physics around it, has no proved counterpart here. **Stops** means neither theory, as stated, says what happens; **open** means the work is not done; **not examined** means nobody has looked yet.

| Region or topic | Standing | What exists now |
|---|---|---|
| Singularities (bang, crunch) | stops | only a cutoff-independent bound is objective (H11); in one model the cutoff is physics, a bounce at 4ρ_c (H12); a repeating bounce conflicts with a finite 4-volume |
| Black-hole interiors | stops | nothing beyond the horizon; the lifetime outside is proved (E5 to E5c) |
| The Planck regime | stops | a postulate about its boundary (O4: λ and β_λ close to zero at M_Pl), not a description |
| Quantum fields in a general state | open | whether ⟨T⟩ counts ticks is not shown; energy eigenstates of closed systems follow E6's argument; frame equivalence (E2) may fail quantum mechanically |
| Relativistic bound states beyond Dirac–Coulomb, non-stationary systems | open | E6d covers the Dirac ground state with an external nucleus, without radiative corrections |
| Which form of Λ | local form taken; global optional | both forms are worked out; [docs/decision-o5.md](docs/decision-o5.md) |
| Einstein's field equation itself, the limiting speed c, three dimensions | not derived | taken from GR; no sibling project derives them |
| The hierarchy v/M_Pl | open | an input everywhere |
| Microscopic origin of black-hole entropy | open | the entropy is imported; it needs no correspondence rule, being a pure number |
| Coordinate time and history labelling | imported | from time-matters (D1, D5), not proved here |
| Gravitational waves, rotating or charged black holes, cosmological perturbations | not examined | — |

## The space of theories

Newton, special relativity, general relativity and quantum theory sit on the corners of a known cube with axes 1/c, G and ħ (Bronstein, Zelmanov, Okun). Objectivity is not a further corner. It is a fourth axis, ε: how strongly the ratio of scales v/Λ_QCD may vary. Every corner of the old cube has ε = 0.

![The shape of the space of theories after L4, L6 and L7: the cGh cube with objectivity's layer built only on the face with gravity (twelve corners, not sixteen), the ladder Newton → SR → GR → objectivity, the edge from quantum field theory to quantum gravity drawn as the desert in the scale μ with what can fill it, and the region with both ħ and G where every open question lies](docs/figures/theory-space-shape.svg)

**The shape.** In the form the bounds use (Model B), objectivity's axis grows only out of the face with gravity: the corners without G have no layer of their own. That makes twelve corners, not sixteen: a cube with a storey on its top face. One edge is not an edge at all. From quantum field theory to quantum gravity runs the desert, 16.7 decades of the scale μ. O6 sits at its foot and the foundation O4 at its head, where no single resident studied meets F2 although F1 can be met (L7); two together meet both (L11). Every open question sits in the shaded region where ħ and G act together. The unfolded view with all sixteen corners (Model A′) is in the [chapter](docs/theory-space.md).

How the new axis depends on the old ones is not fixed by the picture, so three dependency models were computed (L3, L4). An independent variation per unit length is **inconsistent**: as c → ∞ it gives an infinite force. The same variation per unit c⁻² is consistent, and then all sixteen corners are distinct. A variation sourced through gravity is consistent, and it is the form the bounds use (Model B). In it the corners without gravity **fold** onto ε = 0.

![Left: on which faces the two orders of the limits agree, per model. Right: what each corner sees in Model B](docs/figures/theory-space-limits.svg)

**The gap in every model.** A corner is drawn as a point, but a quantum corner is a flow along the renormalisation scale μ (change 5). The edge from quantum field theory to quantum gravity is the **desert**, 16.7 decades from v to M_Pl. [SEED](https://github.com/clickbytes/seed) runs that flow, and [DESSERT](https://github.com/clickbytes/dessert) meters what it may contain. The foundation O4 sits at its top end; objectivity's ratio v/Λ_QCD sits at its bottom end (L6). The map therefore needs a fifth coordinate, μ, which lives only inside the quantum corners:

![λ(μ) along the desert, SEED's three-loop flow: O6 at the bottom of the μ axis, O4 at its top, DESSERT's budget at M_Pl](docs/figures/theory-space-flow.svg)

![The hypotheses of the theory as a graph: the selection rule, O1 to O3 and O6 (proved in the models stated), the postulates O4 and O5, and the tests that bound or would refute them. O4 hangs on a separate branch: it does not follow from the rule.](docs/figures/hypothesis-map.svg)

**Conclusions** (chapter [The space of theories](docs/theory-space.md)):

1. In the form its bounds take, objectivity exists only where gravity does. It depends on every other constant: G (L4), c (L3) and ħ (L5, L6). That form follows from a coupling to the trace of matter, but "only where gravity does" holds only if the coupling scale is tied to the Planck mass (L8); otherwise the field is a fifth force and the corners without gravity do not fold. The free-fall bound makes the tie cost a factor 9·10⁵ in the coupling scale (L15).
2. Its Newtonian corner has absolute time but composition-dependent free fall. Clocks of different matter agree, falling bodies do not (L4). In this form free fall is the sharper test: 4·10⁵ times tighter than the best clock comparison, which leaves at most 1.7·10⁻²¹ at the Earth's surface (L9).

![Time across the ladder, measured: the fractional rate difference of two clocks at the Earth's surface. Newton gives none, special relativity 1.2·10⁻¹² at the equator, general relativity 7·10⁻¹⁰. For objectivity in Model B the bound from free fall leaves at most 1.7·10⁻²¹, three orders under the best clocks.](docs/figures/theory-space-time.svg)
3. Time can be carried across the whole map as a count of ticks times the Compton time (L5). The exceptions are light (P3) and different kinds of matter when ε ≠ 0 (S2).
4. Every unknown lies in one region: the corners with both ħ and G, and the desert edge that leads there.
5. On the desert edge the foundation splits (L7, from DESSERT). λ(M_Pl) = 0 (F1) needs about +0.011 from the desert, which only bosons can supply. A singlet with a vacuum value (any mass from 1 TeV) or SMASH's threshold (10⁸ to 4·10¹⁰ GeV) supplies it. β_λ(M_Pl) = 0 (F2) is met by none of them: it stays at +7·10⁻⁵ whatever the mass, so it fixes no mass. The Higgs-portal dark-matter scalar is excluded, and heavy neutrinos alone make things worse. No self-coupling of the singlet changes this (L10). Two residents together, a singlet with a vacuum value and one seesaw neutrino, do meet both conditions, at y_N = 0.27 ± 0.01 (L11): a conditional number, not a prediction. The condition includes the end scale at which F2 is imposed (a convention; clickbytes `physics/JUNCTION.md`, exploratory), and the window of SMASH up to 4·10¹⁰ GeV is pending the instability scale: at SMASH's inputs the DESSERT engine gives 1.48·10¹¹ GeV against 6.5·10¹² GeV printed by SMASH (AVED, claim 11).
6. Possible further axes (Boltzmann's k, Milgrom's a₀, indefinite causal order) are not on the map; if a fifth level exists, it lies in the unknown corner.

## Chapters

| | Chapter | What it holds |
|:-:|---|---|
| 1 | [The theory on one page](docs/summary.md) | the principle, what follows, the form of the closure, how it can fail |
| 2 | [The theory in full](docs/theory.md) | postulates, every proposition with its proof, the table of bounds, what is not proved |
| 2a | [What would refute it](docs/what-would-refute.md) | each statement or open possibility, what would count against it, where it stands |
| 3 | [Correspondence](docs/correspondence.md) | the dictionary between Einstein and objectivity, and its edges (singularities, the Planck regime, quantum states) |
| 4 | [The space of theories](docs/theory-space.md) | the cGh cube, objectivity's axis ε, three dependency models, the desert as the missing coordinate μ |
| 5 | [Decision O5](docs/decision-o5.md) | the form of the closure, local with an optional global form |
| 5a | [Vacuum discharge](docs/discharge-plan.md) | can the transient dark energy of the global form be a vacuum that steps down by membrane nucleation: tree, results, literature ([notes](docs/discharge-literature.md)) |
| 6 | [Bridges](docs/bridges.md) | how each result connects to established physics, and what is new |
| 7 | [Plan](docs/plan.md) | the order of work, with expected outcomes written before computing |
| 8 | [Review](docs/review.md) | the self-review: every finding and what was done about it |

## What is proved

Each proposition is a Python function in [`proofs/`](proofs/) that fails if the statement is false; the test suite runs every one of them.

| Ids | Topic | Module |
|---|---|---|
| S1–S4 | two origins of mass and the one observable | [`scale.py`](proofs/scale.py) |
| T1–T5 | the trace of the energy-momentum tensor | [`trace.py`](proofs/trace.py) |
| P1–P3 | time as accumulated scale breaking | [`duration.py`](proofs/duration.py) |
| A1–A3 | the trace anomaly | [`anomaly.py`](proofs/anomaly.py) |
| F1–F3 | absolute structure | [`absolute.py`](proofs/absolute.py) |
| C1–C6 | the closure Λ = κ⟨T⟩/4 under sequestering | [`closure.py`](proofs/closure.py) |
| G1–G3 | what sequestering does to mass ratios | [`synthesis.py`](proofs/synthesis.py) |
| H1–H13 | self-consistent histories, singular ends | [`selfconsistency.py`](proofs/selfconsistency.py) |
| E1–E7 | the correspondence with general relativity | [`correspondence.py`](proofs/correspondence.py) |
| L1–L16 | the space of theories: limits, dependency models, the desert as an edge and what can fill it | [`theory_space.py`](proofs/theory_space.py) |
| N1–N11 | the numbers behind the observable O6 | [`core_numbers.py`](proofs/core_numbers.py) |
| N12 | a field with a coupling quadratic in v can carry a percent-level shift at recombination (the window in mass) | [`quadratic_field.py`](proofs/quadratic_field.py) |
| QM (row N12) | what cosmic matter and the electron-positron plasma do to that field | [`quadratic_medium.py`](proofs/quadratic_medium.py) |
| D1–D4 | the Higgs foundation and the desert | [`desert.py`](proofs/desert.py) |
| B1–B7 | bridges to established results | [`bridges.py`](proofs/bridges.py) |

## Run it

```sh
git clone --recurse-submodules https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY
cd SPECIAL-THEORY-OF-OBJECTIVITY
pip install -r requirements.txt
python -m pytest -q                    # every proof, and checks on the documents
python tools/figures.py                # proofs -> docs/figures/*.svg, *.pdf
python tools/build_document.py         # docs/ -> build/objectivity.md
git config core.hooksPath tools/hooks  # optional: run both before every push
```

## How it is published

```mermaid
flowchart LR
  push["git push"] --> hook["pre-push hook<br/>proofs + assembly"]
  hook --> any["any branch"]
  any --> ci["proofs<br/>(ci.yml)"]
  any --> doc["document<br/>(document.yml)<br/>figures, then PDF, HTML, MD"]
  doc --> art["workflow artifact<br/>(preview of the branch)"]
  doc -- "main" --> latest["release document-latest<br/>+ GitHub Pages"]
  doc -- "tag v*" --> ver["versioned release"]
```

Nothing is published unless every proof passes. Each document carries the commit it was built from and the number of passing tests.

<!-- related:start · generated from the relations registry of clickbytes/clickbytes; do not edit -->
## Related projects

Projects of the same lab that this one continues, uses or is used by. The list is generated from [`relations.toml`](https://github.com/clickbytes/clickbytes/blob/main/relations.toml); the terms are in the [glossary](https://github.com/clickbytes/clickbytes/blob/main/GLOSSARY.md).

| Project | Relation | What it means here |
|---|---|---|
| [DESSERT](https://github.com/clickbytes/dessert) | imports from | Its D4 shows that the FOUNDATION conditions F1 and F2 select couplings with one scalar and one heavy neutrino and predict no observable; DESSERT studies which third condition could. |
| [Mass Confusion](https://github.com/clickbytes/mass-confusion) | sibling of | Held as a submodule of the proposal; its translation is named correspondence there (Q-0006). |
| [Quasars](https://github.com/clickbytes/quasars) | sibling of | Held as a submodule of the proposal; no results flow either way yet. |
| [SEED](https://github.com/clickbytes/SEED) | imports from | Takes SEED's row E1 and the running of the Higgs self-coupling (change 5, the renormalisation scale); its proposition D3 reproduces E1. |
| [HRCM (time-matters)](https://github.com/clickbytes/time-matters) | has part | The parent proposal holds this repository as a submodule and takes its results on time, units and clocks (changes 2 to 4); the two hold each other, so a clone is never recursive. |

<!-- related:end -->

## Layout

```text
SPECIAL-THEORY-OF-OBJECTIVITY/
├── README.md                 this page
├── CONTRIBUTORS.md           whose work the theory rests on, and what still has to be read
├── docs/                     the theory: the chapters of the document, in reading order
│   ├── README.md             the reading order
│   ├── summary.md            1  the theory on one page
│   ├── theory.md             2  the theory in full
│   ├── what-would-refute.md  2a what would count against it
│   ├── correspondence.md     3  Einstein ↔ objectivity, and its edges
│   ├── theory-space.md       4  Newton, Einstein, quantum theory, objectivity on one map
│   ├── decision-o5.md        5  the form of the closure
│   ├── discharge-plan.md     5a vacuum discharge: plan, tree, results
│   ├── bridges.md            6  connections to established physics; novelty
│   ├── plan.md               7  the order of work
│   ├── review.md             8  the self-review
│   └── figures/              figures drawn from the proofs (SVG for the web, PDF for LaTeX)
├── proofs/                   one module per group of propositions
├── tests/
│   └── test_proofs.py        every proposition, plus checks on the documents
├── tools/
│   ├── build_document.py     assembles docs/ into one Markdown file
│   ├── figures.py            draws docs/figures/ from the proofs
│   ├── document.css          style of the HTML
│   ├── html-before.html      the HTML's top bar
│   ├── pdf-header.tex        LaTeX settings of the PDF
│   └── hooks/pre-push        the local check before a push
├── archive/                  kept records, not part of the theory
│   ├── handover/             the session page and scripts of 2026-12-07 (D3, D4 read seed_lambda/)
│   └── drafts/               issue drafts, filed as time-matters #34 to #37
├── related/                  the sibling research repositories (git submodules)
│   ├── seed/  dessert/       the renormalisation flow (change 5)
│   ├── time-matters/         units, clocks and histories (changes 2 to 4)
│   ├── mass-confusion/       paradoxes as differences of scale
│   └── quasars/
├── .github/workflows/
│   ├── ci.yml                proofs on every push
│   └── document.yml          the document on every push; published from main and v* tags
├── requirements.txt
└── pytest.ini
```

## Rules

Assumed and derived are kept apart. A negative result is kept. Nothing is called new without a literature search that is described. No parameter is introduced only to fit an expected result. Expected outcomes are written before computing. Records are not deleted.

## Licence

Public domain. Everything written for this project (text, data and code) is dedicated to the public domain under [CC0 1.0](LICENSE): no rights are claimed, and anyone may copy, change and use it for any purpose without asking. Third-party material keeps its own licence; it is listed in [`CREDITS.md`](CREDITS.md) and marked file by file in [`REUSE.toml`](REUSE.toml).

If you think I deserve a contribution, please put my name somewhere in credits list. That should warm my heart <3

## Proposed research follow-up (2026-12-16)

[Physical Sector Separation](docs/physical-sector-separation.md) records a proposed cross-sector invariance control. It does not change the thesis postulates, proof status or release progress.

## Related research proposal

[Material time — universality of material time](docs/material-time.md) describes the proposed comparison and its limits.
