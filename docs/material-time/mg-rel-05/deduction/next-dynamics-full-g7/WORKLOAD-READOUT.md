# D01-R3 measured full-probe size curve and two single-edge schedules

21 December 2026. **Both single-edge B schedules at g7 and each
g3–g6 matched uniform-edge fixture pass exact unaffected-field and
legacy propagation compatibility.** The frozen native relaxation
solver failed at larger sizes and returned computed but wrong-index
values at two smaller sizes. The corrected cache path preserved
scientific outputs and gave separate numerical index diagnostics.

The independent [size addendum](SIZES-ADDENDUM.md) was frozen at
f2d742854a before the g3–g6 measurements. The same fresh B uniform
single-edge root0 history has verified snapshots at every size.
Each row measures full wrapper wall time, graph/artifact SHA
checks and copying, native job interface with I/O, output compression
and readback. Growth/fixture preparation is recorded separately.
One fresh process each old/new, one BLAS thread, 3 GiB VM, nice 10.

| g | Vertices | Original attempted full s | Cached corrected full s | Old relaxation outcome |
|---|---:|---:|---:|---|
| 3 | 174 | 1.503 | 1.487 | COMPUTED, omitted null |
| 4 | 1,038 | 1.752 | 1.766 | COMPUTED, omitted null |
| 5 | 6,222 | 6.941 | 2.112 | FAILED |
| 6 | 37,326 | 36.531 | 5.165 | FAILED |
| 7 | 223,950 | 399.966 | 33.420 | FAILED |

All five comparisons preserve every unchanged native field exactly
and all legacy propagation values/categorical summaries exactly
(zero observed numeric discrepancy). At g3 the old solver returned
.00136018226 and .00423449497, reporting the second returned
value as gap, while independent N01/N02 gives .00136018226.
At g4 old returned .000144050985 and .000291435949, reporting the
second returned value, while the independent reference gives
.000144050985. Neither returned the null level. Small residuals
did not establish first-positive index. The old g5/g6/g7
relaxation calls failed. Their full result archives are retained.
The new N02 numerical index bracket passes each size. The g7
exact dyadic bracket was separately certified. Lower-size N02
values retain their diagnostic scope.

| g7 single-edge schedule | Original full attempted s | Cached corrected full s | Old relaxation s | Old gap |
|---|---:|---:|---:|---|
| Uniform edge | 399.966 | 33.420 | 298.002 | FAILED |
| Synchronous generation | 245.692 | 33.677 | 178.379 | FAILED |

The synchronous full original/cached pair has exact unaffected
core equality and zero legacy propagation numeric discrepancy.
New N02 gap 3.92127404448e-8. Independent exact endpoint
certification passed both signs (b=.0002629006 and .0001744629),
separate from the measured full job. The fast two-shift numerical
candidate also matches N02 within the registered tolerance.
The synchronous fixture has actual native event metadata and
synchronous schedule execution, with separate exploratory seed
words. Raw full outputs, stage times, peak RSS, hashes and gap
certificates are retained in the evidence directory.

## Conditional workload arithmetic

[workload_scenario.py](workload_scenario.py) computes the arithmetic
from the exact 7,680-row metadata map and full receipts.
[Scenario JSON](workload-scenario.json) pins inputs and sums.

If, purely as an illustrative uniform-representativeness scenario,
all 1,536 IDs at each size had the same measured full time as
case0 B uniform-edge single-edge, the sums would be:

| Scenario | Single-worker hours |
|---|---:|
| Original attempted full workload (including failed/invalid gap work) | 190.589 |
| Cached corrected full workload (with numerical index reference) | 18.752 |
| Original full time minus measured relaxation stage | 52.794 |
| Cached full time minus measured numerical gap stage | 13.144 |

These are arithmetic scenarios using measured full job cost,
not a production ETA or an estimate of equal scientific
completion. The original gap has no verified successful outcome
in this five-size curve. Subtracting per-job relaxation stage
time is a component diagnostic, not another full paired timing.
The cache method's exact matched effect on other fields remains
separately established. The corrected solver can leave a gap
withheld on another graph and its scientific domain is not yet
release-wide.

There is no sampling interval for one run per cell. The two
single-edge g7 schedule observations already span 245.692–
399.966 s original attempted wall and 33.420–33.677 s corrected
wall. Larger initial graphs and perturbed domains are separate
benchmark fixtures. Other grammars, histories and kernels have
their own unknown costs. I/O timings are warm local-disk tests,
with original snapshot generation cost excluded from the probe
workload scenario. Shared-host load was not randomized. These
observed ranges are descriptive, not confidence bounds.

Exact gap certificates are a distinct cost, excluded from all
scenario totals. The two g7 single-edge calibration endpoint
pairs took 43.353 s and 37.932 s total. Fast candidate numerical
checks took 2.600 s and 2.483 s, compared to existing N02
11.863 s and 16.858 s within the cached full jobs. The fast
candidate is a separately qualified numerical fallback
opportunity. A wider release must budget source verification,
numerical reference and exact certification independently,
calibrate finite domains and retain holds.

No native task state was computed or overwritten by this
analysis. The [coverage admission design](ADMISSION-DESIGN.md)
remains a separate native-source verification and coordinator
release decision. No native full-probe completion is claimed.
