# Verified exact-path archival staging on a large index

**20 December 2026 · operational improvement.** The active history and pilot
supervisors write append-only compact summaries after a drained audit.
Publication must capture the exact evidence recorded by those windows.
In this checkpoint the previous pathspec-based staging operation for 25,416
paths consumed multiple CPU cores for more than 180 seconds without
finishing. It was terminated by the coordinator. The real index stayed
unstaged and Git released its lock. An isolated 23-path comparison of the
same source worktree produced identical staged entries using direct exact
path updates with times .565 s and .295 s, respectively.

The [replacement helper](stage_window.py) captures the exact audited path
set and expected bytes, stages it first in a disposable copy of the index,
streams the unique staged blobs through SHA256 verification and only then
transfers the verified mode/object/path entries into the real index.
It rejects an already staged index, mismatched source report or artifact
hash, inconsistent task counts or compact summaries, missing or unmerged
selected entries and unexpected staged paths. No frozen worker or
supervisor is changed. Coordinate exclusive Git-index access; the
existing evidence index lock protects the archive metadata.
This helper stages only the supervisor-owned appended indexes and verified
new task artifacts. Before committing, inspect the staged diff and
retain any unrelated user changes. It does not publish by itself.

The [actual receipt](receipt.json) covers the 22:21 and 22:25 CET closed
windows, 1,791/1,984 historical and 8,099/17,680 MG5 pilot tasks.
It selected 25,416 paths (25,415 changed), 726,522,429 source bytes and
verified 21,683 distinct indexed blobs. The disposable direct-update
step took 21.782 seconds. That is a measurement of one phase, not a
full wall-clock speed ratio relative to the unsuccessful old attempt.
The actual native evidence is preserved at commit
a7bb447248d007daaecf45b04d805084fae9e571 and integrated at
3e1553c0d8336eee79cbdd48745584fdc5e95349.
[History receipt](../../window-evidence/history-1797801666319111061.json)
and [pilot receipt](../../window-evidence/pilot-1797801687347921628.json)
are the authoritative compact summaries.

The [tests](test_stage_window.py) independently compare staged objects
against ordinary Git add, check mutated source bytes leave the real
index unchanged and protect pre-existing staged changes. Three tests
passed. Unchanged tracked task states retain the previous audited
evidence. The source selection assumes supervisor output immutability
after recording; it reconciles the complete checked-state counts and
verified compact summary hashes. This is a publication operation,
not an independent numerical re-simulation of the tasks.

Reproduce the isolated controls from this directory:

```bash
python -m pytest -q test_stage_window.py
sha256sum -c SHA256SUMS
```

Coordinator-only operational command from the physics workspace (requires
the existing production worktree and a new receipt path; stages changes):

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
nice -n 10 python STO-NEXT96-analysis/docs/material-time/mg-rel-05/deduction/next-decision-Q-archive/stage_window.py --repo STO-MGREL05-worktree --receipt /tmp/mg-window-new-receipt.json
```

## Second closed-window use

The same helper captured subsequent closed windows at 22:39 and 22:47
CET: 1,821/1,984 historical and 8,268/17,680 MG5 checked tasks. The
[second receipt](receipt-8268.json) selected 6,498 paths (6,497 changed),
187,864,942 source bytes and verified 4,409 unique staged blobs.
Disposable direct-update time 4.735 seconds. Native snapshot commit
33696364c384d68cfc35598301498e87afdd8a5c was merged into the research
checkpoint at 536448c47d5002805d2beae76f130d721e247824.
[History summary](../../window-evidence/history-1797802741905048925.json)
and [pilot summary](../../window-evidence/pilot-1797803049290626296.json)
retain the source hashes. The integration preserved all preceding
research findings, including the native append-only window entries.

## Third closed-window use

The [third receipt](receipt-8457.json) verifies the 22:58 and 23:11 CET
closed windows: 1,851/1,984 historical and 8,457/17,680 MG5 checked tasks.
7,358 selected paths (7,357 changed), 213,033,224 source bytes, 6,565
verified unique indexed blobs and 5.252 seconds for the disposable
index update phase. The native source commit
e8d998d47e5dca4cfc35598301498e87afdd8a5c was integrated at
50142ca3e9750a1be3d9471ca1e9891436939391.
[History receipt](../../window-evidence/history-1797803834861109653.json)
and [pilot receipt](../../window-evidence/pilot-1797804450815119753.json).

## Fourth closed-window use

The [fourth receipt](receipt-1881.json) captures the 23:16 CET native
historical audit while MG5 remains 8,457/17,680 from the previous
23:11 window. Historical coverage is 1,881/1,984. This selected 46 paths
(42 changed), 10,049,850 source bytes and 46 unique staged blobs;
disposable index update .553 seconds. Native commit
cef5a2aada00918d70816d839566524202bcf63b, integration 4a0358ad6cf99dbdd67a5a71e03923984bd077ce.
[History receipt](../../window-evidence/history-1797804940734722300.json).
