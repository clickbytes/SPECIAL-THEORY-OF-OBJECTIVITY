# E4 synthetic phase-diagnostic addendum

**Date:** 2026-12-20
**Status:** Separate analysis-only tooling; synthetic fixtures only. No campaign outputs read. No release-pinned runtime source, protocol, ledger, scheduler, or model input changed.

## Contents and validation

[`e4_phase_diagnostics.py`](e4_phase_diagnostics.py) provides peak-location, Binder-crossing, held-out size prediction, and exact identity-root-memory null helpers. It takes explicit numeric arrays and has no campaign path discovery or artifact reader.

Focused synthetic command:

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_e4_phase_diagnostics.py
```

Result: **6 passed**. Broader independent E4 phase controls plus the existing synthetic phase, pilot-geometry and scaling fixtures:

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_e4_phase_diagnostics.py \
  docs/material-time/mg-rel-05/tests/test_e4_phase_readiness_independent.py \
  docs/material-time/mg-rel-05/tests/test_phase_analysis.py \
  docs/material-time/mg-rel-05/tests/test_pilot_geometry_review.py \
  docs/material-time/mg-rel-05/tests/test_scaling.py
```

Result: **45 passed**. The pre-existing flat-surface counterexample emits one expected SciPy covariance warning. `py_compile` passed for the new module, and `git diff --check` passed for the new code/tests.

## Implemented contracts

### Peak locations

`peak_location` reports `NO_VARIATION`, `NONUNIQUE_PEAK`, `CENSORED_BOUNDARY_PEAK`, `GRID_PEAK_NO_STABLE_PARABOLA`, or `COMPUTED`. A unique interior extremum receives a three-point quadratic interpolation only when curvature and vertex location are stable. `peak_shifts` expects `(size, history, q)` values, uses a common whole-history resample across every size and q point, and reports peak-location intervals plus shifts from the first supplied size. Censored or nonunique bootstrap peaks are counted by status and excluded from location intervals.

### Binder crossings

`binder_crossings` computes Binder curves from centered order values with shape `(size, history, q)`, then compares adjacent size pairs by default. `_curve_crossings` retains all piecewise-linear sign changes and exact grid roots. Results distinguish `ONE_CROSSING`, `MULTIPLE_CROSSINGS`, `CENSORED_NO_CROSSING_IN_WINDOW`, `COINCIDENT_CURVES`, `NO_VARIATION`, and `UNRESOLVED_ZERO_SECOND_MOMENT`.

The bootstrap samples complete history indices once and applies them to all sizes and q values. It returns crossing-count frequencies. Location intervals are explicitly conditional on the point-data number of crossings; they do not silently match roots when the bootstrap changes crossing count.

### Held-out size prediction

`heldout_size_prediction` takes `(size, history)` scalar values, holds out a size index, and selects among the fixed β grid `.25,.5,1` using training sizes only. It requires at least four training sizes plus one held-out size. Each bootstrap resamples histories as complete blocks with the same draw at every size and refits β using training values only. It reports prediction and residual intervals, selected-β frequencies, and `NO_SIZE_VARIATION` when the means are flat across sizes.

### Exact identity root-memory comparison

`identity_root_memory_comparison` compares paired `[root0,root1]` history rows to `identity_root_memory.identity_share`. It reports observed root0−root1, converts the exact positive root1−root0 memory product to the same orientation, and bootstraps complete two-root history blocks. The result is a descriptive departure from the topology-free identity-kernel expectation, not a significance test or an expected curve for the candidate kernel.

## Synthetic controls

- A known size-dependent quadratic peak shift is recovered; shared-block bootstrap intervals preserve the paired history variation.
- Flat, tied, and boundary peak fixtures return explicit no-variation, nonunique, and censored statuses.
- Unique, three-root, no-crossing, coincident, and constant crossing controls return distinct statuses. A generated Binder curve crossing exercises whole-history bootstrap and zero-second-moment handling.
- Exact `2+3/N` synthetic data select β=1 and predict a held-out size; bootstrap resampling uses paired histories across sizes. Constant size means return `NO_SIZE_VARIATION`.
- Synthetic identity-root shares match the exact finite product with root0−root1 orientation, zero residual and a degenerate paired bootstrap interval.

## Assumptions and limitations

Histories must be independent blocks; histories must align across q and sizes for paired resampling. The module does not validate those IDs or artifact provenance. q grids are finite and increasing. Peak locations use local quadratic interpolation; crossings use piecewise-linear interpolation. A crossing outside the observed q interval is only `CENSORED_NO_CROSSING_IN_WINDOW`; extrapolation is not attempted. Multiple-crossing intervals are conditional on the point crossing count and ordinal ordering, so broad intervals or changing counts require a plot and explicit interpretation.

The intervals are pointwise bootstrap intervals, not simultaneous familywise intervals. They do not account for selection among many epsilon slices, observables, branches or peak definitions. The helper does not implement the preregistered densification choice, a complete E4 record adapter, correlation-versus-ancestry analysis, or a full phase-class decision. Exact identity memory is a null control for the identity kernel and topology-free expected dynamics only. No inference about any pilot phase, peak, crossing or root-memory behavior is made.

## Hashes

SHA-256:

| File | SHA-256 |
| --- | --- |
| `e4_phase_diagnostics.py` | `25f8cebee5fda37da9b252c0bae1d3990998b9e2420cab895c0e985a484bfa49` |
| `tests/test_e4_phase_diagnostics.py` | `79097c0a209baeb300b6690edae92897f681136ce8ba93d7a59b2a739a062423` |

**Next unresolved question:** whether the full preregistered E4 grid yields stable peak/crossing features and held-out predictions under whole-history simultaneous uncertainty, once a state-gated result-blind adapter supplies verified complete inputs.
