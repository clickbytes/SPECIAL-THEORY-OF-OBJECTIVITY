# Pilot geometry readout preparation

Status: result-blind readout tooling only. The reader does not scan campaign paths and was exercised only on generated fixtures. It does not update release-pinned code, task inputs, or live campaign state.

## Input and output

Use the CLI with an explicit JSON bundle:

```bash
python docs/material-time/mg-rel-05/pilot_geometry_review.py input-bundle.json review.json
```

The input top-level fields are `schema: "mgrel05.pilot-geometry-input"`, `schema_version: 1`, optional `expected_ids`, and `records`. Every record requires a stable `id`; duplicate and expected-but-missing IDs remain in the output. A record can carry `experiment` (`E4`/`E5`), `status`, `condition`, `history`, `root`, `generation`, `active_D_share`, `f64_benefit`, `size`, `observable`, `summary_value`, `normalized_curve: {x,y}`, and optional saved probe data under `probe`.

E4 records group root order parameters, Binder, variance, and paired root gaps by declared condition and generation. Densification uses only adjacent cells with matched histories, paired roots, and raw 10% F64 values for candidate and shuffle. It computes the paired `shuffle − candidate` F64 contrast at each cell, then scores adjacent cells with the frozen normalized root-gap/F64 changes and lexicographic ties. Missing values remain unranked.

E5 uses distinct finite sizes for held-out correction fits. The adapter supplies raw ball-volume, return, and MSD curves plus fixed-window masks. The finite-size curve readout fits training-only global dH, ds, and dw asymptotes with the fixed beta grid `.25, .5, 1` selected by training RMSE. It independently reports `ds − 2*dH/dw`; it does not enforce that identity. Curves use the preregistered transforms `V/N` vs `r/N^(1/dH)`, `N*P(t)` vs `t/N^(dw/dH)`, and `MSD/N^(2/dH)` vs the same scaled time. It also compares the ds-aware return amplitude `N^(ds*dw/(2*dH))*P(t)` as an alternative. One pooled training-only RMS prefactor per observable/rule is applied unchanged to held-out generations; no graph-specific scale is fit. Curve errors use exact overlap domains and no extrapolation. Grammar C records are marked `BLIND_NOT_READ` before state or artifact access.

E6 retains individual correlation-length censoring, transport crossover status, relaxation status, gaps, and residuals. E7 aggregates heat arrival censoring, wave energy residuals, and dt-halving values while preserving missing rows. Descriptive curve margins are point comparisons, not equivalence decisions.

## Validation

Synthetic fixture command:

```bash
python -m pytest -q docs/material-time/mg-rel-05/tests/test_pilot_geometry_review.py
```

Result: 6 passed. CLI help was checked. The fixtures cover missing expected IDs, paired F64 densification, held-out E5 size fits, training-only scaling prefactors, independent ds-aware return normalization, held-out curve counterexamples, C blinding, and E6/E7 censoring and missingness.

No live pilot bundle was opened. No scheduler, confirmation, or blind work was started.
