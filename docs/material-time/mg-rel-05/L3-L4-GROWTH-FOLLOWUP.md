# L3/L4 growth-probe follow-up (2026-12-20)

## Scope and status

This is a synthetic-method checkpoint for B-01/B-02 and E7 growth transfer. No pilot, confirmation, or blind jobs were run. The current native `base`/`10` snapshot reader validates the runner-written NPZ and native graph hash. Version-1 metadata verification checks schema, task and generation, native graph hash, metadata payload hash, all array hashes, and exact edge ordering. Rewired `10` metadata remains `BLOCKED_TRANSFER` where no verified tag map exists.

## Implemented probes

- E4 phase summaries use the active edge-tag share, retain missing active shares as blocked rows, and group history-block Binder/variance/root-gap statistics by condition and generation. Holdout indices are normalized before training masks; finite-size correction alternatives are the fixed beta grid `.25, .5, 1`. Densification ties use lexicographic grid order.
- Growth-only edge-tag metadata can feed per-condition/generation E4 correlation summaries without scheduling 8,000 additional probe tasks. Result-blind held-out size comparisons report analytic root-memory product, continuous finite-size scaling, smooth crossover, and exponential memory decay; these remain descriptive point-error comparisons, not equivalence tests.
- E7 source classes use individual localized source vertices selected from bounded sampled-distance ranks. Sparse heat and leapfrog wave controls record degree-weighted mass, energy, dt-halving, threshold radii, and censored first-arrival curves. Per-vertex fields are removed from result JSON after the numerical comparisons.
- Verified edge metadata supports sampled line-graph tag correlation, explicit zero-variance handling, and censored/first-nonpositive/e-fold correlation lengths. Birth-gadget groups use exact `vertex_birth` IDs. Event genealogy uses the recorded event endpoints/tags and frozen grammar; replay verifies the final edge/tag state against the native graph snapshot.
- Consecutive verified generation snapshots define the frozen growth checkpoints. At each operator jump, fields and velocities retain old vertex IDs and newborn IDs start at zero. Heat mass and wave energy jumps are recorded separately from fixed-operator residuals. Growth event indices are not treated as physical probe time.
- Event-level graph replay is now possible from stable oriented parent endpoints, event parent tags, child tags, and the declared grammar. Full event-level wave propagation is cost-gated: g7 has about 55,987 events and 279,936 edges. A one-unit interval at `dt=.0625` entails 16 sparse steps per event, on the order of `1.3e11` edge visits before graph bookkeeping. The implemented numerical reference is a two-event synthetic sequence; production E7 uses generation snapshots until a resource benchmark admits event-level execution.

## Synthetic validation

Command:

```bash
python -m pytest -q docs/material-time/mg-rel-05/tests/test_scaling.py docs/material-time/mg-rel-05/tests/test_phase_analysis.py
```

The assigned suite has 30 tests, including a full synthetic `scaling.job` with verified metadata, exact heat/wave controls, metadata tamper detection, uniform and synchronous endpoint event replay through g3, a synthetic g3→g4 transfer, birth-gadget/genealogy controls, censored arrival/correlation controls, and a 20,000-vertex sparse cycle.

The g7-scale cycle method benchmark used `n=M=223,950`, 32 sampled roots, ball radii through 256, and line-graph correlation radius 10. Probe time was 0.501 seconds, peak RSS was 1,105,520 KiB including Python/SciPy imports, and compressed edge storage was 367,222 bytes. This is a bounded method benchmark, not a representative graph-topology timing estimate.

A full synthetic g6 `scaling.job` on a 37,326-vertex cycle, under a 3 GiB virtual-memory cap and single-thread BLAS, completed in 51.388 seconds. Peak RSS was 1,105,520 KiB, temporary fixture/output size was 1,180,767 bytes, and the probe JSON was 1,053,880 bytes. Its growing dynamics status was correctly `BLOCKED_MISSING_CONSECUTIVE_SNAPSHOT`. This fixture benchmarks execution cost, not the actual graph degree distribution. An initial run reached 106 seconds in the prior unbounded ARPACK gap calculation and was interrupted; the revised calculation has a 500-iteration cap and explicit eigenpair residual/positivity checks.

## Code hashes at this checkpoint

| File | SHA-256 |
|---|---|
| `scaling.py` | `aacf161eb1c44f1cf2a88f0f2799c82d5bbb2e6850b1130f4d95203ebae12020` |
| `phase_analysis.py` | `51d6d3d9e9a55ab84473f76d8852be13a151f62499e8fb49cff5a515b09ea315` |
| `tests/test_scaling.py` | `fac9863f4bf2ef59289b7046b0644800416d06d602804d0773f3a9d77c0ef1b6` |
| `tests/test_phase_analysis.py` | `fe71214245c64551a25b58f4e4a5c40d57f8fec9a3f8f9fda1631a147690b472` |

No commit was made by B.

## Remaining limitations

The active generation probe requires two or more consecutive verified snapshots; the synthetic g3→g4 runner sequence passes, while no pilot generation sequence was inspected. Event-level propagation remains cost-gated. The 10% rewired graph has no verified ancestry/tag transfer. The cycle benchmark does not establish memory or runtime on the actual g7 graph degree distribution. Finite sparse solver calibration remains limited to small exact cycle/K2 and existing torus references; larger-graph numerical convergence and power remain uncalibrated. Phase alternatives report point errors only; simultaneous intervals and equivalence decisions remain D's responsibility. A full g6 probe benchmark was not run while D's independent suite was active.
