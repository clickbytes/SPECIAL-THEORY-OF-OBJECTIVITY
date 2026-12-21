# Native variant growth completion failure and real trap audit

21 December 2026. A pre-existing completion mismatch in the original
runner was exposed when the native growth queue reached path_2 and
triangle starts. The legacy cheap geometry estimator explicitly
blocks its own metrics for these graph sizes, while row_complete
and campaign.output_paths require g6/g7 trap artifacts. The variant
growth branch did not produce them. Failure logs stop at assert
check_output(row), after graph snapshots, event sequences and sidecar
metadata have been produced. This is an artifact/validator mismatch
specific to the missing trap measurements in these tasks.

[Protocol](PROTOCOL.md) and [independent variant auditor](variant_trap.py)
apply the original bridge-union definitions at actual N and cross-check
with a separate CSR low-link implementation. The wrapper only writes
real audited trap data for g6/g7 with explicit legacy_metrics_status
BLOCKED. All original native graph/metadata rows retain their existing
fields and source hashes. Actual observed graph size, bridge count,
F16/F64, all original thresholds and perturbation validation are in
each new trap file.

## Actual isolation tests

[Read-only fixture tests](isolated_check.py) copied two real failed
family50 h201 T-root TD candidate growth task folders, path_2 and
triangle, which already had all underlying graph snapshots. Original
failure state and log hashes and each of 50 original artifact digests
are preserved in [original isolation receipt](isolated.json).
Both isolated cases passed all independent audits and gained exactly
four real trap artifacts. Original runner.complete and
campaign.check_output then accepted each task. A corrupted snapshot
copy was rejected before output. Native source files retained byte
identity.

| Actual case | g7 N | F64 base | F64 disturbed | Replay state |
|---|---:|---:|---:|---|
| path_2 |447899|.551285|.541450|COMPUTED|
| triangle |671847|.558911|.549920|COMPUTED|

[Second full isolation replay](isolated-replay.json) verified the
original run_one and output manifest after replaying both task
histories. All 54 source and augmented files remained byte-identical.
Process peak 528260 KiB and 797948 KiB, respectively, and replay wall
time 31.16s and 46.62s including closure validation. The tests did not
change any live artifact or code.

## Operational recovery

[Failure capture](capture_failure.py) acquires the native manager and
scheduler locks after a drain, archives all failed states plus logs
and partial-artifact hashes and every transitive blocked dependency.
[Versioned growth worker](growth_worker.py) invokes the unchanged
native cached scheduler with a post-growth audited trap augmentation
on variants. Original worker and release hashes remain unchanged.
The versioned [manager](../next-decision-Q-manager/PROTOCOL.md) can
route future native growth windows to this external wrapper and
records the new method hashes. A separate direct recovery window
must first clear already FAILED original states, retaining their raw
records and dependency archives. Never create a nominal trap file
merely to satisfy validation. Full legacy geometry metrics for the
variant start remain technically blocked while actual new geometric
probes use their verified snapshots.

Run from this directory with one BLAS thread and 3 GiB VM:
python isolated_check.py --repo /path/to/verified/native/STO --output /tmp/variant-replay.json --replay.
The source fixture must retain the original failed state and partial
artifacts for these two task IDs. Live recovery follows only after
the previous manager drains. [Manifest](SHA256SUMS).

## Actual drained failure and first live recovery

At 00:36 CET the original growth manager failed closed. The
[complete failure receipt](failure-20261221/receipt.json) preserves
44 FAILED native states (all the known missing-trap assertion),
605 direct/transitive BLOCKED states, failed logs and partial
artifact hashes. The corresponding raw aggregate audit/report and
the supervisor log are retained with their own manifest. 9376 native
computed states were reported with 7655 pending, 44 failed, 605 blocked.
No status was overwritten until that evidence was captured.

At 00:37 CET a separate transient native growth recovery unit
mgrel839-growth-recovery started with the validated external wrapper
and three original scheduler workers, 3 GiB VM per process and one
BLAS thread. The first three actual recovered paths completed at
00:38–00:39. [First live recovery check](first-live-recovery.json)
verifies all 50 pre-failure artifact hashes per recovered task, plus
four actual new trap artifacts and stable native state hashes. The
native scheduler had already reopened 31 dependency-blocked rows.
This is meaningful live recovery progress; the full recovery and
remaining native growth are still ongoing. The old supervisor
was inactive, the original ledger and runtime file hashes were
retained.

The first-live checksum scan actually caught five recovered tasks
by 00:39:42; the earlier three-event journal checkpoint was the
first reported subset. All five retained their 50 previous artifact
hashes and four new measured trap files.

## Second independent validator fault

The first live recovery exposed a triangle shuffle failure before
graph completion. The native motif-birth assertion checks shared
vertex index >=2; initial vertex 2 for a three-vertex starting graph
has no motif-birth label. The [variant-only corrected validator](variant_verify.py)
replaces exactly two native guards with shared >= self.initial_n.
The independent reviewer checked every ordered slot/type path
through three replacements for both roots: 1,110 single-edge,
2,810 path_2 and 5,198 triangle states. All native-successful
outputs identical, and 1,700 previously failing triangle fixture
states now pass with all invariants. The exact weighted-degree sum
is 16t plus the initial total (0,2,6); the original field retains
16t for exact replay. The native delta bound still holds in
those controls and in the variant star bound proof. Single-edge
verification is unchanged. No graph update rule is altered.

[Actual isolated triangle matched-shuffle replay](initial-vertex-replay.json)
reproduced the exact h201/r0 original failure and then ran the
original complete native g7 worker using the variant-only validator
and actual independent trap augmentation, with COMPUTED state,
full output manifest and the exact offset checked at each g3–g7
vertex snapshot. The [test code](initial_vertex_check.py)
also checks 96 tiny sequences. [Startup dependency recovery test](test_recovery.py)
demonstrates that the existing native recovery method safely reopens
a previously blocked child when its parent is already computed after
a crash, preserving the previous blocked-state JSON. The new
[growth worker](growth_worker_v2.py) invokes that method under the
existing scheduler lock and adds validator provenance. The first
direct recovery unit still runs the earlier trap-only wrapper; after
its drain all newly failed states will be captured again before
the corrected second wrapper is used.

## First native recovery drained, second variant correction

At 00:55:16 CET the trap-only direct recovery window completed.
Native scheduler drained audit 9,438 COMPUTED, 8,209 PENDING,
3 FAILED and 30 BLOCKED among the 17,680 original pilot IDs.
[Independent first-recovery audit](../next-decision-Q-variant-review/FIRST-DRAIN.md)
compares all 44 previous FAILED tasks and 605 previous blocked rows.
All 44 now COMPUTED, 560 blocked reopened to PENDING, 12 became
COMPUTED, three reached the distinct initial-vertex validator failure
and 30 direct descendants remain BLOCKED. Every one of the original
44 retained all 50 pre-failure artifacts and acquired four genuine
trap files; prior blocked versions have been archived.

[Second failure receipt](failure-second-20261221/receipt.json) captures
the three uniform-edge triangle matched shuffle validation failures,
30 dependency-blocked rows, exact underlying partial artifact hashes,
raw logged exception and full direct recovery window journal.
All three match the scoped initial-vertex validator diagnosis.
The versioned second direct recovery unit
mgrel839-growth-recovery-v2 started at 00:56 CET under the
original scheduler with three workers, 3 GiB VM per process and
one BLAS thread, 180-second admission budget. It uses the independently
validated initial-vertex guard and the genuinely audited variant
trap artifacts. Both failure archives were captured before this
new recovery. At this checkpoint it has not yet drained.
