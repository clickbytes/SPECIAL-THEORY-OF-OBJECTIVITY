# C-CAP8 · One synthetic g8 trace fits in memory

The five numerical searches agreed on one prescribed trace. The
independent reference check stops at g7. **The g8 interval is method
agreement only.** No production release or scientific inference follows.

[Scope frozen](PROTOCOL.md) at `2b85ca4c`. [The worker](bench.py)
extends the C2 fair TD stream to 335,923 events, representing 1,343,694
vertices and 1,679,616 edges. Each g8 search keeps the g3 prefix
and the slot and birth arrays (1,681,343 input bytes), reconstructing
terminal matrices in reverse. No full-size g8 graph, adjacency or
eigensolve is used. Each search runs in a new process with one BLAS
thread at nice 15 under a 3 GiB VM cap. All runs are serial.

## Times and resource peaks

[Recorded data](result.json) include wall and CPU time, ambiguity logs,
trace hashes, per-process peaks and endpoint checks. Each cell below
is a single measurement on a shared machine. Process time includes
startup, trace build, compilation of all required solvers and endpoint
rechecks. Solve time excludes compilation and post-search cross-checks.
VmHWM measures resident memory of the Python worker and its loaded
native solver. It excludes the separate compiler process.

| Method | g7 solve s | g8 solve s | g8 whole process s | g8 VmHWM KiB | g8 VmPeak KiB |
|---|---:|---:|---:|---:|---:|
| Original | 2.688 | 17.079 | 19.979 | 145,352 | 183,188 |
| Guarded scalar v2 | 2.692 | 17.110 | 20.050 | 145,000 | 183,184 |
| Guarded block v3 | 3.014 | 18.289 | 21.230 | 145,672 | 183,184 |
| Double proposal, v2 acceptance | 1.631 | 8.511 | 11.504 | 145,652 | 183,192 |
| Double proposal, v3 acceptance | 1.544 | 8.554 | 11.497 | 145,316 | 183,188 |

The assisted g8 solves took about half the original search time in
this instance. They still used long double for final acceptance.
Neither mixed search needed a bracket expansion or fallback. Each
unassisted g7 search and each g7 double proposal held three trials.
Each corresponding g8 search held one. All guarded mixed-precision
endpoint counts resolved. The numerical variants share the same
elimination identity and are susceptible to correlated errors. See
the [near-pole audit](../reduction-audit/README.md).

## Numerical checks

At g7 the edge file hash matched [C2](../C2/costs.csv). The independent
degree-weighted inverse iteration took 3.565 s and ten iterations,
returning 1.1493354554644785e−7. Relative disagreement with the two
C2 references was below 1.01e−9. The estimate lies strictly inside
all five g7 brackets. Their largest relative midpoint discrepancy was
below 2.41e−8.

At g8 all five midpoints were 1.1288900685357817e−8. The intersection
of their intervals was [1.1288900250150393e−8, 1.1288901120565241e−8].
Both endpoints were recounted by a second pivot order for every method.
All lower counts equaled one and all upper counts were at least two.
The next accuracy test would use an independent full-graph solver under
a separate memory review or verified sign bounds. A single scratch
trace cannot establish a typical cost, error rate or scaling law.

## Replay

From this directory use Linux, the C1 Python environment and g++ with
C++17 support. `bash run.sh` writes fresh measurements to standard
output. Durations and memory vary. To inspect the published evidence
without rerunning the benchmark use

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c INPUTS.sha256
sha256sum -c EVIDENCE.sha256
python -m pytest -q test_capacity.py
```
