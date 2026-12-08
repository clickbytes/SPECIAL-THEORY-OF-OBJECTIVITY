# Objectivity: the General Theory of Objectivity

[![proofs](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/actions/workflows/ci.yml/badge.svg)](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/actions/workflows/ci.yml)
[![document](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/actions/workflows/document.yml/badge.svg)](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/actions/workflows/document.yml)
[![release](https://img.shields.io/github/v/release/clickbytes/THEORY-OF-OBJECTIVITY?label=release)](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/releases/latest)

**Status: a proposal, not a confirmed theory.** Unpublished and not peer reviewed. Every ingredient is known physics. What is proposed is how the pieces fit together. This repository states the proposal, proves what can be proved, and says of everything else whether it is imported, postulated or open.

**Read it as one document:** [HTML](https://clickbytes.github.io/THEORY-OF-OBJECTIVITY/) · [PDF](https://clickbytes.github.io/THEORY-OF-OBJECTIVITY/objectivity.pdf) · [all releases](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/releases). The document is rebuilt from [`docs/`](docs/) on every push to `main`, after the proofs pass.

Author: Paweł Potępa (clickbytes).

## The idea

> A statement about the world is **objective** exactly when it stays the same under every admissible change of description at once.

Einstein's relativity is this principle for one change of description, the change of coordinates. The proposal is that five changes belong together:

| # | Change of description | What stays the same |
|:-:|---|---|
| 1 | coordinates | intervals, causal order |
| 2 | units (a common scale of all masses and lengths) | ratios of masses, of rates, of lengths |
| 3 | the reference clock | ratios of rates between processes |
| 4 | the labelling of a history | the order of records |
| 5 | the renormalisation scale | physical amplitudes; the flow itself |

Read as a selection rule: **an objective theory contains no absolute structure except the causal class.** General relativity is this theory with changes 2 to 5 frozen. The theory departs from it in one observable (a composition-dependent drift of v/Λ_QCD, "O6"), which current experiments bound and a ²²⁹Th nuclear clock will test. It has one open choice, the form of the closure for Λ ([O5](docs/decision-o5.md)).

## Chapters

| | Chapter | What it holds |
|:-:|---|---|
| 1 | [The theory on one page](docs/summary.md) | the principle, what follows, the open choice, how it can fail |
| 2 | [The theory in full](docs/theory.md) | postulates, every proposition with its proof, the falsifier table, what is not proved |
| 3 | [Translation](docs/translation.md) | the dictionary between Einstein and objectivity, and its edges (singularities, the Planck regime, quantum states) |
| 4 | [Decision O5](docs/decision-o5.md) | the one open choice, global or local, laid out for the author |
| 5 | [Bridges](docs/bridges.md) | how each result connects to established physics, and what is new |
| 6 | [Plan](docs/plan.md) | the order of work, with expected outcomes written before computing |
| 7 | [Review](docs/review.md) | the self-review: every finding and what was done about it |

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
| E1–E7 | the translation to general relativity | [`translation.py`](proofs/translation.py) |
| N1–N11 | the numbers behind the observable O6 | [`core_numbers.py`](proofs/core_numbers.py) |
| D1–D4 | the Higgs foundation and the desert | [`desert.py`](proofs/desert.py) |
| B1–B7 | bridges to established results | [`bridges.py`](proofs/bridges.py) |

## Run it

```sh
git clone --recurse-submodules https://github.com/clickbytes/THEORY-OF-OBJECTIVITY
cd THEORY-OF-OBJECTIVITY
pip install -r requirements.txt
python -m pytest -q                    # every proof, and checks on the documents
python tools/build_document.py         # docs/ -> build/objectivity.md
git config core.hooksPath tools/hooks  # optional: run both before every push
```

## How it is published

```mermaid
flowchart LR
  push["git push"] --> hook["pre-push hook<br/>proofs + assembly"]
  hook --> any["any branch"]
  any --> ci["proofs<br/>(ci.yml)"]
  any --> doc["document<br/>(document.yml)<br/>PDF, HTML, MD"]
  doc --> art["workflow artifact<br/>(preview of the branch)"]
  doc -- "main" --> latest["release document-latest<br/>+ GitHub Pages"]
  doc -- "tag v*" --> ver["versioned release"]
```

Nothing is published unless every proof passes. Each document carries the commit it was built from and the number of passing tests.

## Layout

```text
THEORY-OF-OBJECTIVITY/
├── README.md                 this page
├── docs/                     the theory: the chapters of the document, in reading order
│   ├── README.md             the reading order
│   ├── summary.md            1  the theory on one page
│   ├── theory.md             2  the theory in full
│   ├── translation.md        3  Einstein ↔ objectivity, and its edges
│   ├── decision-o5.md        4  the one open choice
│   ├── bridges.md            5  connections to established physics; novelty
│   ├── plan.md               6  the order of work
│   └── review.md             7  the self-review
├── proofs/                   one module per group of propositions
├── tests/
│   └── test_proofs.py        every proposition, plus checks on the documents
├── tools/
│   ├── build_document.py     assembles docs/ into one Markdown file
│   ├── document.css          style of the HTML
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
