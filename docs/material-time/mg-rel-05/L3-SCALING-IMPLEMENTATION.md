# L3 scaling implementation checkpoint — 2026-12-20

## Scope and evidence status

This is an implementation checkpoint, not an E5 measurement. No campaign probe job, pilot, confirmation, or blind task was started. `scaling.py` supplies the exact `result_path(task,g,tag)` and `job(task,g,tag)` hooks expected by `campaign.py`. Probe results are written atomically beside the corresponding growth data. The module reads only a completed growth graph and, for `tag=10`, the completed degree-preserving 10% perturbation snapshot.

## Implemented estimators

The module uses adjacency lists, bounded breadth-first search, and discrete-time simple random walks; it does not allocate dense graph matrices. It records source-uniform ball-volume estimates, return probability, Monte Carlo standard errors, graph-distance squared displacement, fit windows, fit standard errors/95% intervals, graph and snapshot hashes, sample rule and seed words. Small graphs up to 32 vertices use all vertices as sources; larger graphs use 32 deterministically seeded uniform sources and 32 walk replicates per source. Fit objects can be unresolved when fewer than four valid points remain. The enclosing record is `COMPUTED` when numerical probes and integrity checks succeed; exponent/model conclusions are individually `NOT_IDENTIFIABLE` pending calibrated comparison.

The main implementation uses the source-uniform discrete walk and graph metric. It does not yet implement the separately requested stationary-weighted return/transport cross-check, exact sparse heat semigroup, normalized wave propagation, alternative schedule or initial-graph generator, or E5 full-curve training/held-out comparison. The existing campaign plan does not encode the non-standard schedule and initial graph contrasts, so those remain prerelease proposals only. No grammar C data were accessed.

## Calibration evidence

Running `python docs/material-time/mg-rel-05/calibration.py` regenerated the current finite-reference table. Exact normalized continuous heat/Fourier calculations give:

- Cycle side 4096: dH 0.9803157, ds 1.0040499, dw 2.0000000; all lie within 5% of the known values.
- Square torus side 512: dH 1.9482861, ds 2.0207231, dw 1.9926839; all lie within 5%.
- Square torus side 256: dH is unresolved due to insufficient prespecified ball-radius points; ds 2.0303749 and dw 1.9893694 lie within 5%.
- Rooted binary tree depth 16: held-out log-volume RMSE is 2.1904928 for a power model and 0.0685065 for an exponential model, rejecting the power form for this finite reference.

These are checks of `calibration.py`, not validation of the new sparse Monte Carlo implementation. Its source-sampling uncertainty and finite-size bias have not been compared against exact graph outputs. Therefore no claim is made that this implementation resolves the preregistered 5% exponent or 10% curve margins on measured graphs. H4 remains unresolved and no release inference is available.

## Reproduction and source identity

- Calibration: `python docs/material-time/mg-rel-05/calibration.py`
- Syntax validation: `python -m py_compile docs/material-time/mg-rel-05/scaling.py`
- Focused tests: `pytest -q docs/material-time/mg-rel-05/tests/test_scaling.py` (5 passed)
- Task identifier collision check: imported `campaign.make_plan()`; 10,640 rows, 10,640 unique IDs, 0 collisions. This was plan construction only; no jobs were run.
- Implementation SHA-256: recorded in coordinator handoff; source is currently uncommitted.
- Relevant preregistration: `PROTOCOL.md`, E5 paragraph and calibration paragraph.

Focused exact graph checks now pass for cycle ball volumes, periodic square-torus ball volumes, and a rooted binary-tree exponential ball-volume control. The suite also verifies fixed-window fit failure retention, isolated-vertex rejection, and corrupted graph-hash rejection. These are geometry/control checks; Monte Carlo return-probability error coverage against exact transition probabilities remains untested and must precede any estimator-release recommendation. Schedule/initial graph transfer must be added as explicit task proposals without changing the frozen pilot ledger, and must remain gated from grammar C.
