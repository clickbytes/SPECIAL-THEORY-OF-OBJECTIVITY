# NEXT-96 C · Numerical controls, capacity and clock transfer

## What the controls establish

[C1](C1/fixtures.json) compares FP64 sparse propagation to dense
eigenfunction solutions **only on 13–20 vertices**. A localized unit
field at vertex zero evolves under the symmetric normalized Laplacian L.
For heat and lazy walks, multiplying the field at i by sqrt(d_i/d_0)
converts it to probability. The operators are exp(−tL) and (I−L/2)^k.
Their slow modes have the same eigenvectors but different decay laws.
The wave has zero initial velocity. The energy diagnostic uses velocity
Verlet with displacement and velocity at the same time. It avoids the
half-step offset discussed in the [earlier numerical review](../../../../E7-SYNTHETIC-PROPAGATION-INDEPENDENT-REVIEW.md).

All four sparse eigensolves agreed with the exact slow subspace, including
the two-dimensional cycle eigenspace. The largest slow-mode residual was
8.30e−16 or less. All 16 walk/heat checks met 1e−11 mass and field bounds.
Across 24 wave paths the maximum field error was 0.01821 or less and
the largest relative energy drift was 1.127% or less. Halving dt reduced
the maximum field error by a factor above 3.5 in all 12 comparisons.

A spectral self-check on the four graphs recovered the imposed 1.5
time dilation on the four-candidate grid. With the same spectral
formula on both sides, zero matched loss is a wiring check. A deliberately
incompatible wave dilation of 0.5 produced raw return-vector L2 errors
of 1.128–1.647. [C3](C3/clock-plan.json) proposes a finer independent
solver calibration for Q3 and C4. None of C1–C3 tests a shared physical
time or reports a fitted clock for a growth campaign.

## C2 capacity

[Two scratch fixtures](C2/costs.csv) use the same synthetic TD prefix.
Birth labels are independent fair bits and selected slots are prescribed
before replay. Timings are elapsed seconds measured once under shared
load. These fixtures measure the cost of applying prescribed labels,
excluding any cost of sampling them from a growing control network.

| Generation | Replay | Sparse setup | 8 BFS traversals | One short probe | Dual-shift gap | VmHWM KiB | NPY bytes |
|---|---:|---:|---:|---:|---:|---:|---:|
| g6 | 0.033 | 0.015 | 0.0075 | 0.220 | 0.620 | 94,312 | 373,376 |
| g7 | 0.206 | 0.248 | 0.231 | 3.709 | 4.240 | 234,096 | 2,239,616 |

BFS saves order and predecessors. The distance cost excludes intervention
selection, distance scoring, genealogy and resampling. Each short probe
uses eight lazy steps, four heat evaluations and 128 wave steps at
dt=1/16, kappa=1, through time 8. C3's finer steps, longer horizon and
additional sources require a new cost review. This run cannot be compared
as a full-job speedup against the [E4–E7 envelope](../../../../E4-E7-RESOURCE-ENVELOPE.md).

The worst two-shift relative gap discrepancy was 1.38e−9 or less.
Private scratch checks killed a child during staged replacement, verified
the old snapshot, deliberately corrupted it and restored identical bytes
from the in-memory graph. Recovery from full process loss needs durable
inputs. The CSV's VmHWM comes from /proc/self/status and is cumulative
in the worker. Generic receipt ru_maxrss may include pre-exec launcher
memory. Disk sizes are edge arrays with NPY header only.

## Read-only reproduction

From this directory use the pinned versions in the receipts and normal
Python assertions. C1 and C3 reproduce the files on this host. C2 time
and memory vary. Each command verifies its direct prerequisite. The
original publication commands refuse to overwrite prior attempts.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python controls.py | cmp - C1/fixtures.json
python capacity.py
python clock_design.py | cmp - C3/clock-plan.json
```

## C4 synthetic calibration

Under the [Q3 release](../Q/Q3/clock-release.json), [C4](C4/calibration.json)
tests all 64 localized sources on C1's four static graphs. The heat fit
uses the 61 candidate factors specified by C3.1. The target uses exact
eigenfunction returns at doubled tick intervals 2, 4, 6, 8. The prediction
uses sparse exponential action, lazy iteration and velocity Verlet.
The first-order wave block exponential is cross-checked against dense
matrix exponentials at times 2, 4, 8 and 16. The graph-theoretic distance is
BFS. These fixtures have no growth history for the separate genealogical
distance proposed on TD graphs. The JSON includes radii, interval-censored
first detection and early outside fractions by source.

| Graph | Sources | Largest matched normalized RMSE | Wrong-wave normalized RMSE |
|---|---:|---:|---:|
| Path | 13 | 0.00004428 | 1.62602 |
| Cycle | 16 | 0.00005368 | 1.61130 |
| Grid | 20 | 0.00001774 | 1.60671 |
| Branched | 15 | 0.00002346 | 1.61370 |

Both common dilations (1 and 1.5) were recovered exactly. The largest
matched loss spans the two dilations and all three processes. In the
deliberate mismatch, heat and walk are scaled by 1.5 and wave by 0.5.
The separate wave optimum lies on the grid boundary and is therefore
marked unresolved under the identifiability rule. The common fit
nevertheless misses the wave by more than the required 0.10 on every
fixture. These deterministic checks test sensitivity to imposed rates.
They do not estimate the error of transfer to independently grown graphs.

Across output times every 0.05 through 16 and kappa values 0.5, 1, 2,
the largest weighted mass drift was below 1.39e−13. Relative wave energy
drift stayed below 0.000138. The maximum step-halving difference
was below 0.000326 and the largest wave field error against the block
exponential was below 0.000434. All calibration guards passed. C5 still
requires Q4 and A5. Reproduce in the same capped shell with
`python calibrate.py | cmp - C4/calibration.json`.
