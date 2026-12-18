# Material Time — next research work, scoped to Objectivity

Date: 2026-12-18. **Proposed work; no claim promoted and no experiment yet performed.** Owner-approved write scope: SPECIAL-THEORY-OF-OBJECTIVITY, objectivity, time-matters, time-matters-paradox-studies, mass-confusion. Other repositories are literature/read-only references, not participants. [Scope and rollback](material-time-maintenance.md).

## Shared target and nulls

Distinguish proper time, a measured process rate, the detector signal and a biological/chemical state variable. For a stable intrinsic process under controlled local conditions, the SR null is laboratory mean lifetime tau_lab = gamma * tau0 (or rate R_lab = R0/gamma). A provisional exponent k in tau_lab = tau0 * gamma^k provides a phenomenological comparison, not a physical theory. A differential two-process ratio K = (R_A2/R_B2)/(R_A1/R_B1) tests channel-specific changes; a common scaling cancels, so K cannot alone test the common gamma law. Retain the joint covariance, and require independent velocity and rest calibration. A missing cell stays missing. No electron requires knowledge of absolute speed. No biological exemption, redshift correction or universal material half-life is inferred.

## P0 — source owner: SPECIAL-THEORY-OF-OBJECTIVITY

Start from [programme index](material-time.md), [R2 audit](material-time/hour-data-audit/readout.md), [R3 audit](material-time/hour-data-audit/geometry-extended-readout.md) and [existing plan tree](plan.md). Do not alter accepted proof status without the existing proof gate.

1. Make one normalized evidence table (proposed `docs/material-time/evidence-matrix.csv` with schema/data dictionary). One row per publication/run/process/setting: carrier, isotopic and charge state, internal process, mass, independent speed measurement vs inferred beta, gamma, lab/rest duration or rate, units, uncertainty and covariance group, path/clock conditions, acceptance, source locator, correction history, independence group, evidence tier and explicit missing fields.
2. Make a separate two-speed eligibility table; tag measured vs inferred quantities and common rest estimates; no mixing lab time, proper-time reconstruction or half-life. Cross-check public source figures and unit conversions. Record what can be tested today, not just what has a published number.
3. Freeze a protocol for one state at two moderate boosts, calibrated independently by dual time of flight, with cause-labelled nuclear decay versus charge-exchange/beam loss, measured controls, synchronized clocks and ground-state controls. Include likelihood, calibration covariance, finite observation, event censoring, power curve, exclusion rule, equivalence margin and held-out analysis. Use R21 ideal sample counts as planning only.
4. Separate synthetic validation from empirical inference. Existing LHCb 400 educational reconstruction is selection-sensitive and has no independent parent speed. Request analysis-grade PV/SV, covariance, selection/trigger/calibration and feed-down data before an empirical exponent fit. Publish null and alternative comparisons even if neither can be identified.
5. Repair reproducibility/CI: investigate failed proof/document jobs once logs available, run documented local checks, pin environment and data manifests. Do not weaken existing checks or pretend CI passed.

Exit: source-linked evidence matrix + reproducible scripts + frozen protocol + a result/blocked gate with quantified uncertainty. Update research documentation only; do not change thesis progress on preliminary work.

## P1 — time-matters (HRCM): independent clock and rate comparison

Existing [local handoff](https://github.com/clickbytes/time-matters/blob/main/docs/material-time.md), tracking [#50](https://github.com/clickbytes/time-matters/issues/50), D1-085/D1-092 and AGENTS/WORKFLOW. Use the existing issue and direction records rather than silently create a release. Review Pm/Pr single-boost table, independently trace velocity, timing, charge state, branching, exposure, losses and rest reference. Seek the missing second matched boost; Ge-72/Ru-94/CSRe are prospective paths, not direct substitutions. For each eligible case calculate gamma R_lab/R_rest and uncertainty. Prespecify k=0, k=1 and free k, plus differential K with covariance; perform loss/acceptance simulations and null recovery. Compare within the same state and environmental conditions. If no independently matched data are available, report missing cells and acquisition request. Exit: source-linked D1/D5 candidate record + independent dataset eligibility + uncertainty/power; follow local issue/release procedure.

## P2 — objectivity: mathematical consistency and finite material systems

Existing [finite intervals note](https://github.com/clickbytes/objectivity/blob/main/docs/material-time.md) and proofs/trace.py. Derive and verify proper-time integral for a composite carrier, distinguish total mass, binding and internal transition energy, stress and boundary flux. Compare fixed momentum vs fixed velocity preparations; stationary, moving, accelerated, breathing and open-boundary cases. Use common Lorentz transformations and same endpoints in tests. Investigate proposed material-time coupling only as explicit covariant toy with clear units, null limit and conservation assumptions; distinguish passive covariance from physical Lorentz symmetry. Show how a differential channel coupling would change a measurable ratio; prove where existing data are unidentifiable. Exit: derivation, stated assumptions, negative tests and independent symbolic/numeric reproduction before any proof promotion.

## P3 — time-matters-paradox-studies: adjudicate anomalies

Existing [anomaly review](https://github.com/clickbytes/time-matters-paradox-studies/blob/main/docs/material-time.md) and [#36](https://github.com/clickbytes/time-matters-paradox-studies/issues/36). Open the appropriate local research task only under AGENTS/record/release rules. Build a case table: OPERA calibration/correction, GSI modulation vs mean lifetime, Mössbauer rotor frequency vs broadening, NA62 selection vs lifetime, LHCb selection vs direct measured lifetime. Account for independent replication, shared data/hardware, uncertainty, selection, competing explanations and whether the measurement actually tests kinematic time dilation. The synthetic LHCb control is not CERN evidence of violation. Preserve earlier verdict unless its local evidence gate is met. Exit: source/correction lineage and a predeclared verdict rubric (replicated residual, instrumental/model issue, known local physics, unresolved/insufficient). No new anomaly claim by default. Canonical compendium changes through version branch/build, not hand-editing generated README/paper.

## P4 — mass-confusion: composition and scale dependence

Existing [composition/binding controls](https://github.com/clickbytes/mass-confusion/blob/main/docs/material-time.md), C-0001, and repository AGENTS. Compare elementary, nuclear, electronic and molecular transitions with matched internal conditions. Isolate isotope at fixed transition family, mechanism at fixed carrier, and rest/binding energy with their uncertainties. Fit a small hypothesis set: universal k, mechanism-dependent k, mass-dependent k with fixed dimensionless scaling and nuisance terms. Check rank, confounding, charge state, temperature, external fields, recoil, sensitivity vectors and covariance; report non-identifiability when no orthogonal comparison exists. No extrapolation to cosmology or biological ageing. Exit: source matrix + identifiability/negative control + a falsifiable measurable contrast, via local question/record/version build workflow.

## Shared sequence and decision gates

- First close source schema/eligibility and CI diagnostics (P0), then P1/P2 can progress independently as data/derivations permit. P3 and P4 consume only vetted inputs. Nothing requires modifying other laboratories.
- Primary discriminator: same process, same state, independently measured beta at two settings. Secondary discriminator: two different processes per setting on a matched carrier or trajectory. Do not infer k from inferred p/E alone.
- If no independent velocity/rest reference or selection control: BLOCK empirical inference; continue bounded synthetic checks. If compatible: report interval and predeclared equivalence margin, not proof of universal agreement. If discrepant: repeat with alternate detector, calibration and independent data before claim promotion.
- Once the next checkpoint exists, update only affected files in the exact allowlist with their appropriate local governance. Separate scientific uncertainty from repository status. No blanket PRs.


## R4 progress — 2026-12-18

- R22 initial retrospective inventory is now [CSV](material-time/evidence-matrix.csv), [schema/eligibility](material-time/evidence-matrix.md) and [validator](material-time/validate_evidence_matrix.py). Local structural checks pass; new primary-source extraction, masses and covariance remain outstanding.
- R23/R27 [candidate acquisition protocol](material-time/two-speed-acquisition-r23-r27.md) drafted, awaiting feasibility, independent calibration and freeze before real data. No empirical k estimate from incomplete pairs.
- R24/R25/R26 scoped local work packets published (merged document or research branch/issue as local governance permits). See [active receipts](material-time-maintenance.md). No experimental stage represented as complete merely because a plan is written. R28/R29 remain conditional on calibrated data and independent replication.
