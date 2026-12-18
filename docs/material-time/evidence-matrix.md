# R22 — evidence matrix and gate dictionary

**Retrospective inventory, not new measurements or independent replications.** The 28 rows transcribe selected numerical quantities from the pinned [R3 evidence snapshot](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/545dab93765a710af8dbdcfac20875a67e86f2d2/docs/material-time); sources have not been independently reread for this pass. Expand row-by-row as primary data become available. One row per reported observable/setting, not one row per independent experiment. A missing value is empty, never zero. No human/biological extrapolation. Scope: the five-owner allowlist only.

## Fields

- id: stable row key; carrier/state/process/setting describe the physical preparation and register condition; no claim that the carrier's mass alone explains its rate.
- beta, gamma: reported dimensionless setting when available, otherwise blank; no new inferred values filled in. velocity_basis says what was actually available; reported gamma is not independent TOF.
- observable, value, unc_minus, unc_plus, unit, frame_basis: the actual quantity, nominal quoted marginal uncertainties if available, units and frame/reconstruction basis. Some quantities are ratios, device performance, or operation durations rather than lifetimes. Do not mix them. Blank uncertainty is not zero. Diagnostic error bars are conditional.
- tier: literature-summary, literature-reconstruction, retrospective-fit, figure-source or educational-retrospective. No row represents a newly independent experiment.
- lineage: shared source/observation family; do not treat rows in one group as independent evidence. Cross-group independence is not established by distinct labels. Full covariance matrices and independently verified masses/exposures are missing and must be obtained from source before fitting.
- source: primary publication/dataset or prior native record; prior_locator resolves within this directory to the pinned audit where the reading level and caveats are recorded.
- gate and limitation: reason the row cannot alone support the proposed independently calibrated, mechanism-dependent two-speed inference. A complete four-cell comparison requires identical local preparations per channel, two matched settings, independent kinematics/rest reference, shared covariance and selection/beam-loss controls. None of the 28 rows fulfils this complete gate in conjunction with the others.

## Two-speed eligibility

| Family | Available | Missing / ruling |
| --- | --- | --- |
| muon/pion D1-092 | separate strong single-channel SR comparisons | different species/boost, not four matched cells |
| Pm/Pr D1-085 | two partial rates at nominal gamma 1.43 | second setting absent; isotope/state/branching differences controlled |
| Xe-124 RDDS | two beam velocities | common upstream length and Doppler-inferred speeds; not two independently measured decay rates |
| Ge-72 | two nearly equal boosts and two detector channels | negligible leverage, shared ions, independent calibration unresolved |
| Ru-94 | state-resolved survival at one boost | separate cause labels, differential loss calibration and second speed |
| D0 educational records | reconstructed geometry/distributions | no parent independent velocity or calibrated selection |
| Th/Sr2/Al/I2 | transition metrology/transport feasibility | matched moving comparison, environment and reference chain |
| macroscopic/biological | heterogeneous observables | no equivalent controlled rate comparison or biological-age endpoint |

Independent speed metrology CSRe 2021 [source](https://doi.org/10.1103/PhysRevAccelBeams.24.042802) is a prospective hardware route, not a row with a measured decay-vs-speed pair. The R3 audit documents its calibration constraints. The inventory intentionally does not claim exhaustive coverage of every SR experiment.

## Reproduction check

Run `python docs/material-time/validate_evidence_matrix.py` from root or `python validate_evidence_matrix.py` here. This checks schema, number domain, lineage, source and gate completeness; it cannot verify physical truth, external source accuracy or data independence. A source reviewing agent should extend the schema with raw data hashes, source reading level per run, mass, exposure, covariance and corrections before any likelihood fitting.
