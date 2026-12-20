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
