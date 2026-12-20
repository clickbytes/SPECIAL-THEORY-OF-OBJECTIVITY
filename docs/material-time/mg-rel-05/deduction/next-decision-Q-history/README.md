# MG4 historical campaign complete

21 December 2026, following the [20 December 23:58 CET native
audit](../../window-evidence/history-1797807493741654744.json).
All 1,984 depth tasks in the conditional historical plan are computed.
The outstanding 1,660-task remainder contains 996 spectra and 664
mode records with 1,328 verified projector ranks. Together with the
original 324-task focus, the complete plan contains 1,188 spectra,
796 mode records and 1,592 verified ranks. All 2,040 initial cheap
rows were previously verified.

The original thresholds, six history blocks and native conditional
depth plan were unchanged. The [full archive review](historical.json)
reuses those histories and is therefore exploratory.

| q, epsilon | Candidate T/D G1 | Balanced T/D | Identity T/D | Shuffle T/D | Common composition screen | Ordering screen |
|---|---|---|---|---|---|---|
| .75,.10 |6/6,6/6|6/6,6/6|6/6,6/6|5/6,6/6|No|Yes|
| .75,.25 |6/6,6/6|6/6,6/6|6/6,6/6|6/6,5/6|No|Yes|
| .50,.25 |6/6,6/6|6/6,5/6|6/6,5/6|6/6,6/6|Yes|Yes|
| .25,.50 |5/6,6/6|6/6,6/6|5/6,6/6|6/6,6/6|Yes|No|

All four meet the original candidate interior criterion. The two
shuffle failures at .75,.10 and .75,.25 occurred before depth
admission. Four further full-G1 failures across the other branches
are included. The [.50,.25 focused historical result](../../../mg-rel-04/DEPTH-FOCUS.md)
is the only pair satisfying all three legacy criteria. That point was
selected from four on these same six histories. The fresh [E1
pilot](../next-decision-Q-e1/README.md) independently reproduces its
large continuous effect and leaves the stricter G1 probability open.

| q, epsilon | F64 shuffle minus candidate at g7 disturbed, T | D |
|---|---:|---:|
| .75,.10 | .10889 [.06232,.15547] | .15968 [.13034,.18901] |
| .75,.25 | .14104 [.11919,.16288] | .16713 [.15457,.17970] |
| .50,.25 | .12739 [.11372,.14106] | .13102 [.12167,.14037] |
| .25,.50 | .02871 [.02558,.03183] | .03009 [.02341,.03677] |

These intervals are simultaneous exploratory intervals across 90
complete columns, six paired whole-history blocks. The preplanned
96-column family is unavailable because the original conditional
admission omitted two shuffle spectra/mode sets; those six missing
columns have n=5 available means without full-family intervals. The
first attempted readout failed closed. [Correction](PROTOCOL.md) retains
all 96 contrast columns and the original full-plan screen; it reports
complete-column intervals separately. No silent imputation.

Rank-16 trap-share benefits in complete columns are positive, with
means .02579–.15381 and their simultaneous lower bounds above zero.
The two n5 partial means are .13524 and .14913. F64 balanced differences
have magnitudes below .00430 on average. Identity differences have
magnitudes below .01335; most intervals cross zero. The controls' own
exact-matched shuffles were absent in MG4, so the new matched-control
mechanism study is required to discriminate inherited order from
the specific neighbour-copy kernel. No universal geometry claim follows
from this historical finite grid.

[Readout code](readout.py) requires a source repository with the fully
audited MG4 evidence materialized. From this directory use:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python readout.py --repo /path/to/complete/STO --output /tmp/mg4-full-review.json
cmp historical.json /tmp/mg4-full-review.json
sha256sum -c SHA256SUMS
```

The two live read-only replays were byte-identical with source checksums
retained inside the result. The closed history supervisor has no further
tasks. All authorized old historical measurements are finished.

Verified native archival source commit eb2656a94e7178c0b0ed4c4a269a10e22e999d7e. [Staging receipt](archive.json).
