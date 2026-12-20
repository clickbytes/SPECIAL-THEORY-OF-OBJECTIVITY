# REC01 generation and measurement

The [protocol](PROTOCOL.md) was committed at e5036266 before executing
[the generator](experiment.py). Run from a disposable checkout of this
directory to avoid overwriting the archived outputs.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
python -m pytest -q test_experiment.py
python experiment.py
```

The first run produced [240 observations](observations.json), [1,200
snapshot arrays](snapshots.npz) and an empty [failure list](failures.json).
An isolated second execution reproduced all three files byte for byte
with Python 3.13.5, NumPy 2.2.4 and SciPy 1.15.3. Other libraries or
hardware can change floating-point results. The [three synthetic tests](test_experiment.py)
compare both control roots with native replacement, and check shock and
replay invariants on separate histories. No pilot or held-out files enter
generation.

## Coupling and reproducibility

Each edge is an oriented pair with a mutable active-list slot. Draw the
same parent slot at event t for all arms, swap the last edge into its
position, then append the six children in [TD patch order](../mechanisms.py).
Independent step-indexed uniforms select inheritance (U1 < 0.5), otherwise
a flip (U2 < 0.25), otherwise the tag of the neighbor with zero-based rank
floor(U3 × neighbor count) among lexicographically sorted oriented edges.
An isolated parent retains its tag in the copy branch. Changes in
neighborhood can change the neighbor selected by the same uniform. This
coupling is one particular counterfactual, so trajectory differences need
a coupling-sensitivity test before generalization.

Memory permutes all active tags uniformly, preserving the total. For
topology, draw two unused slots without replacement, require four distinct
endpoints, randomly reverse the second edge with probability 1/2, then
swap the right endpoints. Reject duplicates and disconnected proposals.
Keep tags by slot and remove accepted slots from future selection. Record
all 11 accepted slot pairs and total attempts. Stop after 10,000 attempts
if incomplete. Replays force the unperturbed future births at every step.

## Snapshot and estimator conventions

All arrays in the NPZ are numeric. Keys are formed as
`h{history}_r{root}_g{g}_{arm}_{field}`. The fields are oriented `edges`
(M × 2), slot-aligned `tags` (M), cumulative event `births` and parent
`slots` (both length (M−1)/5), and 64 common `sources` sampled without
replacement at each size. Vertex IDs start at zero.

* `anchor_volume` counts all vertices within the stated hop radius,
  including the source, for each original vertex. `volume` averages
  those counts over the separate uniform source sample.
* `f64` uses [native bridge cuts](../../mg-next/MG2-01/run.py). For each
  bridge take the smaller component after removal if it has at most 64
  vertices. Divide the cardinality of the **union** of selected components
  by N. Nested components do not count twice. F16 uses the analogous cutoff.
* `interface` divides the number of unlike unordered incident edge pairs
  by all unordered incident edge pairs. `active_d` averages binary tags
  over active slots. `tag_mismatch` compares corresponding slots to control.
* `gap` is the secondary symmetric normalized Laplacian gap returned by
  [two shifted solves](../probe_acceleration.py), with residuals in
  `gap_diagnostic`. A failed solve would be recorded separately and
  would not enter as a zero. Paired shifts share numerical machinery.
