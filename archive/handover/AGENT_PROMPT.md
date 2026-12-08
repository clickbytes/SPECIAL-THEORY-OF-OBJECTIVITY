# Handover prompt for a local agent: the clickbytes research programme after the session of 2026-12-07

You are a coding and research agent working on the owner's machine, with git, Python 3.10+ and network access. You take over a long chat session (in Polish) that built several results and one new repository. This page is the whole context. Read it to the end before you touch anything.

## 0. Ground rules

- **Language.** The owner writes Polish in chat. Everything written into a repository is English. When you report to the owner, answer in Polish and end with a short plain-language summary headed **"Na chłopski rozum:"** (the owner's standing preference for the HRCM/time-matters work; use it for every report on this programme).
- **Each repository has its own rules, and they win over this page.** Read `AGENTS.md`, `CLAUDE.md` and the workflow file of a repository before you change it (sections 2 and 4 say which).
- **Honesty rules shared by all repositories.** Assumed and derived are kept apart. Negative results are kept. A record is never deleted or renumbered; it changes status. Novelty is marked honestly (`known`, `reformulation`, `new` only after a literature search that the record describes, `unknown`). No parameter is introduced only to fit an expected result. A number in a document comes from a script or a record, never typed twice.
- **Changing the formulation of a hypothesis needs the owner.** `HYPOTHESIS.md` of time-matters and of mass-confusion change only with the owner's approval. Propose; do not adopt.
- **Do not push to a remote, open pull requests, create repositories or change submodule pins on `main` without the owner's word in the chat.** Prepare branches and show the diff.
- Before work: `git status --short --branch` in every repository you touch; read commits that arrived since the pins below.

## 1. The repositories

All under the GitHub account `clickbytes`.

| Repository | Role | Commit read in the session | Read first |
|---|---|---|---|
| `clickbytes/seed` | the SEED programme: is there one initialising parameter λ behind the constants? Three-loop SM running (`src/seed/rgegpu`, GPU engine; `experiments/2026-12-07-iter134/rge134.py` reference), sealed predictions E1–E14 | `6f871ee` (merge of PR #183, iteration 164) | `handoff.md`, `docs/framework-core.md`, `docs/plan-graph.md`, `docs/predictions.md` |
| `clickbytes/time-matters` | HRCM: "binding", time and matter; directions D1, D3 (completed), D5; registry of claims; proofs | `7dbacb5` (release 0.10.66) | `AGENTS.md`, `CLAUDE.md`, `WORKFLOW.md`, `HYPOTHESIS.md`, `OPEN_QUESTIONS.md`, `TODO.md` |
| `clickbytes/research-boilerplate` | the template: records C/Q/D/T/S/I, `build.py` validator, `research.py`, branch model `main` + `version/0.Y`, releases `0.Y.Z` | `46b32b1` | `AGENTS.md`, `docs/FRAMEWORK.md` |
| `clickbytes/mass-confusion` | new study made from the template in this session: paradoxes as possible differences of scale between kinds of matter | local commit `dc29c88` on `main`, branch `version/0.1`; **not pushed** (the session had no write access) | `AGENTS.md`, `HYPOTHESIS.md` (draft), `docs/CONTEXT.md`, `related/README.md` |
| `clickbytes/quasars` | planned, **not created**: atlas of astronomical objects and the cosmic timeline | — | task T-0004 in mass-confusion (needs the owner) |

Other repositories of the owner exist (`recurrent-abiogenesis`, an NPR renderer); they are outside this programme.

### 1.1 Getting mass-confusion onto GitHub

The owner received `mass-confusion.bundle` and `mass-confusion.zip` from the session; the same bundle is in this handover package. The GitHub repository `clickbytes/mass-confusion` exists and may be empty.

```sh
git clone mass-confusion.bundle mass-confusion
cd mass-confusion
git branch -a                       # main and version/0.1
python build.py --check             # expect: 39 records, 15 checks OK
python build.py --test              # expect: all 23 tests pass
git remote set-url origin https://github.com/clickbytes/mass-confusion.git
# push only after the owner says so:
# git push -u origin main version/0.1
```

### 1.2 Submodules (task T-0003 of mass-confusion)

`related/README.md` pins three sibling repositories and `related/fetch.py` clones them into `related/<name>/` (ignored by git). T-0003 asks to turn them into submodules. Do it on a branch, not on `main`:

```sh
git switch -c research/submodules version/0.1
git rm --cached -r related/time-matters related/seed related/research-boilerplate 2>/dev/null || true
# remove the ignore lines for related/<name>/ from .gitignore first
git submodule add https://github.com/clickbytes/time-matters related/time-matters
git submodule add https://github.com/clickbytes/seed related/seed
git submodule add https://github.com/clickbytes/research-boilerplate related/research-boilerplate
git -C related/time-matters checkout 7dbacb507d43f68610b8cdb52d71c147759b1d9d
git -C related/seed checkout 6f871ee          # the session read 6f871ee; related/README.md still pins cfc5f1e
git -C related/research-boilerplate checkout 46b32b1e66b7038e2e21b73ff17499fa5d5053d6
git add .gitmodules related && git commit -m "Pin sibling repositories as submodules (T-0003)"
```

Then: update `related/README.md` (seed's pin moves from `cfc5f1e` to `6f871ee`; say why: iterations 140–164 were read, rows E1, E12, E14), retire or keep `related/fetch.py` as a fallback (record a decision), close T-0003 with a line saying by what, and re-run `python build.py --check`. A new pin of a sibling counts as re-reading its source record (S-0009 time-matters, S-0010 seed): update the reading level and date there.

## 2. What the session found, by thread

Numbers below were computed in the session. The scripts are in the package (`seed_lambda/`, section 3). Treat every number as "computed in a prescribed model", not as established physics.

### 2.1 The "desert" and SEED + foundation(λ)

**Setup.** Measured inputs m_t = 172.57 GeV (pole), M_h = 125.20, α_s(M_Z) = 0.1180, M_W = 80.3692, m_ν ≈ 0.05 eV are matched at M_t (Buttazzo et al. 2013, eqs. 55–60) and run with three-loop SM β-functions (exact copy of seed's `rge134.py`) to M_Pl = 1.22·10¹⁹ GeV; new fields run at one loop (terms derived from the Coleman–Weinberg potential, checked against SM 24λ² and −6y_t⁴). The foundation:
F1 λ(M_Pl) = 0 and F2 β_λ(M_Pl) = 0 (solved in code); F3 Φ(−τ) = CPT Φ(τ) and F4 Λ = ¼⟨T⟩ (postulates only).

**F1+F2 is not new.** It is seed's lead 43 and rows E1/E5: asymptotic safety (Shaposhnikov and Wetterich, arXiv 0912.0208) predicted M_h ≈ 126 GeV with it. Seed already has E1 (pole 170.97 ± 0.48) and E14 (m_t(m_t) = 161.44 ± 0.29).

| Result | Numbers | Status |
|---|---|---|
| SM alone | F1 needs m_t = 170.97 GeV (1.6 below measured); then β_λ(M_Pl) = +1.3·10⁻⁴; α_s ± 0.0009 moves λ(M_Pl) by 0.0023, more than the 0.002 budget | reproduces seed E1 |
| SM + real scalar S (1 TeV, λ_S = 0.1) + seesaw N | κ = 0.3046, y_N = 0.5713, M_N = 1.98·10¹⁴ GeV; F1 and F2 met | computed |
| S as all dark matter (`s_relic.py`) | κ_F1F2 ≈ 0.29–0.33 for 0.3–5 TeV; κ_relic ∝ M; crossing M_S = 981 GeV, κ = 0.3044, Ω_S h² = 0.119; σ_SI = 8.5·10⁻⁴⁶ cm² | **excluded**: after LZ 2024 a thermal real singlet must be ≳ 20 TeV at NLO (Escudero and Hambye, arXiv 2505.02408). Below 1 TeV S is under-abundant but f·σ_SI ≈ 8.6·10⁻⁴⁶ stays; above, it over-closes. Known physics. |
| Light asymmetric S (~5 GeV, from Ω_c/Ω_b = 5.36) | h → SS branching 75–99% for κ = 0.05–0.3 | excluded by invisible-Higgs limits (~10–15%) |
| N and the baryon asymmetry | η_B = 6.1·10⁻¹⁰ needs ε ≈ 1.2·10⁻⁵ vs Davidson–Ibarra max 2·10⁻² (efficiency fit for K ≈ 46) | works; needs ≥ 2 heavy N; compare seed E8 (one modulus τ) and iteration 160's conflicts |
| Peccei–Quinn field + N (`pq_window.py`) | κ ≈ 0.07 at λ_S = 0.1, threshold jump 0.012, M_N ≈ 4–9·10¹³ GeV; **m_ρ ≤ 4.4·10¹⁰ GeV (10^10.64) for every λ_S and every KSVZ variant**; λ_S ≲ 0.3 (0.4 has no perturbative solution); m_a ≥ ≈ 180 μeV·√λ_S (5.8 μeV at λ_S = 0.001, 101 μeV at 0.3); KSVZ quark changes y_N by 0.02–0.04 only | **this is SMASH, seed row E12** (iteration 159 found the instability scale 4.5·10¹⁰ GeV with `seed.rgegpu`). New relative to E12: F1+F2 solved jointly with N at M_Pl, and the λ_S scan. An earlier "80–500 μeV" claim in chat was withdrawn: it held only for λ_S ≈ 0.2–0.3. |
| Naturalness (found late) | portal gives δm_H² ~ κ m_ρ² ~ 10²⁰ GeV²; N gives ~ y_N² M_N²/16π² ~ 10²⁴ GeV² (Vissani bound) | **open wound** of the PQ + N picture; seed iteration 162 already notes v/M_Pl is an input |

**Time in the desert.** In the radiation era t ≈ 2.3·10⁻⁷ s/(T/GeV)²: M_Pl ≈ 10⁻⁴⁵ s, N ≈ 10⁻³⁵ s, SM λ = 0 ≈ 10⁻²⁷ s, 1 TeV ≈ 10⁻¹³ s, electroweak transition ≈ 10⁻¹¹ s. Above the transition v = 0 and SM particles are massless: matter does not tick (f = mc²/h = 0). The only unconditional process is the change of scale, d ln T/dt = −H. This maps onto D3-011–D3-013 of time-matters (an interval without activity leaves no record unless some process runs unconditionally).

### 2.2 The Theory of Objectivity (proposal, needs the owner)

The owner asked to set SEED and time-matters side by side with Einstein, find the gaps and state "THE THEORY OF OBJECTIVITY". The chat proposed:

**Principle.** A statement is objective iff it is invariant under all admissible changes of description at once: (1) coordinates (Einstein), (2) units / conformal scale (D3), (3) reference clock (D5), (4) labelling of a history (D1), (5) renormalisation scale (SEED). This extends principle 3 of HRCM 0.9.

**Central object.** The trace of the energy-momentum tensor T^μ_μ, the divergence of the dilatation current (Callan–Coleman–Jackiw): for matter T = −ρc², i.e. tick density × h; in QFT it contains the anomaly Σ β_i O_i; F4 sets Λ = ¼⟨T⟩ (Kaloper–Padilla sequestering, mass-confusion C-0010, Q-0006); for massless radiation T ≈ 0 (the desert).

**Postulates.** O1 two invariant structures: causal (conformal class, light cones, Weyl tensor; not material, D3-003) and scale breaking T^μ_μ (material). O2 time is broken scale: objective duration is the integrated scale breaking along a history; where T = 0 only order exists. O3 scale breaking has a classical source (masses from v and Λ_QCD) and a quantum one (β-functions). O4 foundation: the Higgs sector does not break scale at M_Pl (F1, F2); postulate. O5 closure: Λ = ¼⟨T⟩, the vacuum curvature set by the history of ticking; future collapse. O6 observability: matter-carried time is observable only through non-universal scale breaking.

**Gaps and deductions** (each wants a record):

| Id | Gap | Deduction | Kind |
|---|---|---|---|
| L1 | D3-015 open for quantum fields | the unit convention survives iff the regulator scale is transformed too; otherwise the trace anomaly acts differently on Higgs-made and QCD-made mass (dilaton literature: Damour–Polyakov 1994, Damour–Donoghue 2010) | known mechanism; conditional closure of D3-015 |
| L2 | D3-008: no difference of scale between kinds of matter | in the SM masses have different origins: leptons ∝ v, nucleons ∝ Λ_QCD (~99%). A field shifting v/Λ_QCD gives EP violation (MICROSCOPE, η ~ 10⁻¹⁵), m_e/m_p drift (optical vs hyperfine clocks), and free-fall deviations of the D1-097–D1-102 kind | gives D3-008 an observable form |
| L3 | common time, ARC-058, D1-078 | exact iff v/Λ_QCD is constant in space and time; desert fields (PQ radial mode, dilaton) are natural sources of rank two | test via clock comparisons |
| L4 | arrow of time, ARC-043 | RG flow is irreversible (a-theorem, Komargodski–Schwimmer 2011); proposal: cosmic cooling along it is the arrow | hypothesis |
| L5 | hierarchy v/M_Pl | see the naturalness row above; touches both desert residents | open |
| L6 | prediction not put in by hand, ARC-044 | SEED has some (m_ρ bound, m_a–λ_S relation, S excluded), but they enter HRCM only if F1+F2 are derived from an invariance principle | partial |
| L7 | GR dynamics, limiting speed, three dimensions (ARC-040, 045, 046) | none of the theories gives them | open |
| L8 | F3, CPT mirror | published realisation: Boyle, Finn, Turok 2018 (CPT-symmetric universe; heavy-neutrino dark matter, lightest neutrino massless) — a branch competing with the axion | to compute |

**Honest status.** All ingredients are known physics. The proposal is the unification of five changes of description and the reading of T^μ_μ as one object (clock of matter, β-functions, source of Λ, emptiness of the desert). HRCM level: HRCM-S at most, not HRCM-M. Verify every citation above before it enters a record; the chat quoted several from memory.

### 2.3 Earlier threads of the same session (already in mass-confusion or seed)

- Regime atlas (η = 1 boundaries as powers of α, β = m_e/m_p, α_G), three-energy cold sphere (C-0003), radial acceleration relation (C-0004, C-0005), King limit for luminous black holes (C-0006), Hawking vs CMB crossing times (C-0007), end-state conjecture (C-0008), dark-energy scale vs v²/M_Pl (C-0009), sequestering (C-0010), heavier electron and the Hubble tension (C-0011), neutron lifetime gap (C-0012), matter ticks 1.1·10¹²¹ vs de Sitter 3.3·10¹²² (C-0002), the convention theorem (C-0001). Questions Q-0001–Q-0006, tasks T-0001–T-0005.
- Seed iteration 114: the dark-matter numerical coincidences are not beyond chance (an overstatement in chat was corrected).
- An interactive map of all problems was published as a private artifact (claude.ai artifact "Mapa wszystkich problemów"); not in any repository.

## 3. The handover package

```
handover/
  AGENT_PROMPT.md            this page
  mass-confusion.bundle      git bundle of mass-confusion (main + version/0.1)
  seed_lambda/
    seed_lambda.py           INPUTS, CODE (F1/F2 residuals), DECODER (matching, RK4 in ln mu^2), SOLVE (Newton), STRUCTURE, CLOCK, STATUS
    sm3loop.py               exact copy of seed experiments/2026-12-07-iter134/rge134.py (seed 6f871ee)
    s_relic.py               freeze-out of S, Omega_S h^2, sigma_SI, the F1+F2+Omega crossing
    pq_window.py             PQ field + N, KSVZ option, lambda_S scan of the stability window
    README.md, example_output.txt
    curves.npz               lambda(mu) for the three curves of the panel
    s_relic_scan.npy, pq_scan.npy, pq_window.npy
  figures/
    seed_lambda_panel.png/.svg     white scientific panel (English), before the PQ branch; its panel h is outdated
    tablica_seed_lambda.png/.svg   the same content as a school chalkboard (Polish)
```

Reproduce before you rely on anything: `python seed_lambda/seed_lambda.py` (two examples, seconds), `python seed_lambda/s_relic.py` (~2 min), `python seed_lambda/pq_window.py` (~6 min). Needs numpy and scipy. Smoke-test values: relic at 1 TeV, κ 0.3046 → 0.1236; PQ at m_ρ = 10^10.5, λ_S 0.1 → κ 0.0692, y_N 0.2873.

## 4. Where each result goes, and how

### 4.1 seed (follow `docs/framework-core.md` section 2: literature first, plan committed before the run, control, null, records, audit and tests, merge; then update `docs/plan-graph.md` and regenerate the tree with `scripts/make_plan_tree.py`)

Propose **iteration 165**: "F1+F2 with the SMASH content and a seesaw N, solved at M_Pl; the λ_S scan of the stability window." Port `pq_window.py` onto `seed.rgegpu` (the GPU engine; float64 must match `rge134.run`). Compare with E12 and iteration 159; add outcome lines rather than new sealed rows unless the owner asks. Record S-as-dark-matter as a negative (`docs/negatives.md`) with the LZ citation. Record the naturalness wound against v/M_Pl (iteration 162). Bit budget: say whether any of this changes the +9.85-bit envelope (it should not; it is a consistency check of E12).

### 4.2 time-matters (follow `AGENTS.md`: every idea gets a GitHub issue with labels; results go to `registry/dN.toml` and `proofs/`; direction branches `dN-name`, topic branches `dN/topic`; releases bump `HYPOTHESIS.md`, `README.md`, `pyproject.toml`, tag `hrcm-X.Y.Z`)

Open issues (do not create them without the owner's word; draft their text):
1. `idea`, `d3`: "D3-015 for quantum fields: the trace anomaly as the obstruction to the unit convention" (L1). First step: literature on Weyl rescaling with a fixed regulator; the dilaton couplings of Damour–Donoghue.
2. `idea`, `d3`, `d1`: "An observable difference of scale: v versus Λ_QCD" (L2, L3), with the MICROSCOPE and clock-comparison numbers; ties to D1-097–D1-102 and ARC-058.
3. `idea`, `needs-author`: "The Theory of Objectivity as a reformulation of principle 3" (section 2.2). It changes the formulation, so it is a proposal for the owner, recorded like ARC-055 and ARC-050.
4. `idea`: "The desert as an epoch without ticking" (section 2.1, D3-011–D3-013), and "the arrow of time as RG irreversibility" (L4, ARC-043).

### 4.3 mass-confusion (follow its `AGENTS.md`: `python research.py new KIND "TITLE"`, `python research.py set`, prediction before result, one iteration per `version/0.Y`)

- Finish T-0003 (section 1.2) and push only with the owner's word.
- New sources (verify DOIs; record reading levels honestly): Escudero and Hambye 2025 (arXiv 2505.02408); Ballesteros et al. 2016 (SMASH); Elias-Miró et al. 2012; Kaloper and Padilla 2014 (if not already S-00xx); Damour and Donoghue 2010; Boyle, Finn and Turok 2018; Komargodski and Schwimmer 2011.
- New claims: S-as-dark-matter excluded (known); the PQ stability window independent of λ_S and KSVZ (reproduction of E12; novelty `known` until searched); the m_a–λ_S relation (`unknown` until searched); the naturalness wound; the trace T^μ_μ as the common object (proposal, `reformulation` at most).
- New questions: "Does a field shifting v/Λ_QCD give the difference of scale that Q-0003 asks for, within MICROSCOPE and clock bounds?" (this is the natural first iteration, version/0.1, answering Q-0001's demand for a refutable statement); "Which desert content survives F1, F2, Ω_c, η_B and naturalness at once?"
- Q-0001 asks for a refutable statement of the hypothesis: propose one built on O6 and L2, for the owner to accept.

### 4.4 quasars

Do not create the repository. T-0004 in mass-confusion records the open decision; the owner chose the name "quasars" in chat. If the owner says yes: instantiate it from research-boilerplate with `init.py --name "Quasars" --slug quasars --author clickbytes --repo clickbytes/quasars`, and move the atlas and timeline threads (C-0006, C-0007, C-0008) there by reference, not by copy.

## 5. Order of work

1. Reproduce section 3 (scripts) and section 1.1 (bundle, validator, tests). Report any mismatch before anything else.
2. T-0003 submodules on a branch; show the diff.
3. Draft the seed iteration-165 plan (literature first) and the time-matters issue texts; do not file or merge.
4. In mass-confusion: sources and claims of section 4.3 on `version/0.1`; open the first iteration on the v/Λ_QCD question with its prediction written before any calculation.
5. Report to the owner in Polish: what was decided, what changes in each hypothesis, what it opens; one recommended next question with the reason; end with "Na chłopski rozum:".

## 6. Checks before you report

- `python build.py --check` and `--test` pass in mass-confusion; the time-matters and seed test suites pass where you touched them.
- Every number you quote is printed by a script in this package or a record in a repository.
- Every citation has a checked DOI or arXiv id and a reading level; anything quoted from memory says so.
- Nothing was pushed, filed or merged without the owner's explicit word in the chat.
