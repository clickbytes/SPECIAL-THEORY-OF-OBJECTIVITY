# D01-R2 production-size benchmark and supplemental executable

20 December 2026, input revision 4c1429c151 (merged #107).
Prior [D01-R1](../next-decision-N-correction/README.md) passed synthetic
g3-g5 controls and small exact checks. This is a separate research
prototype; the native release, scaling.py, active workers and states
are immutable. No family 51/52 artifacts or blind grammar C.

## Matched performance and parity

Use native family50 h201, grammar TD, candidate q50/a25/b25, first
available history by protocol order; both roots, g6 and g7, base and
10% degree-preserving disturbance. Preflight found both growth task
states marked COMPUTED and all eight candidate snapshot names present.
Before calculating, validate frozen release and growth output manifests,
graph/metadata/snapshot digests and connectivity. Tag 10 metadata
BLOCKED_TRANSFER is admissible for fixed-graph transport only; no
ancestry metric is evaluated. Require same native vertex degrees for
each base/10 pair. Do not select by numerical outcomes. A failed
verification retains the row as held.

Run one fresh process per method per fixture, fixed native source IDs,
times .25,.5,1,2, native kappa and dt. Alternate old/new order between
fixtures. Both methods time only the fixed propagation and summary
workload, with any graph loading and source-override selection outside
the timed section. Corrected records carry extra fields. Record wall
time, RSS, serialized byte count, graph/snapshot hash, source IDs,
same-source frozen/corrected parity. Legacy numerical field and summary
differences must be <=1e-10 absolute and category matches exact.
Arrival output deliberately differs (initial detection and mass).
Record ties and discrepant category values without widening threshold.
Retain all failures/timeouts. No full worker acceleration inferred.

Admission checks before each process: one BLAS thread, 3 GiB VM, nice
10, >=7 GiB MemAvailable, >=4 CPUs of one-minute load headroom,
>=15 GiB free disk. Do not compete with active workers. If temporarily
unavailable, perform independent code work and retry within time
budget. A method timeout at 420 seconds is a recorded incomplete
measurement; keep its counterpart independently if feasible. Finalize
by 23:15 CET. Order g6 first, followed by g7, alternating root/tag
order. No additional candidate selection. Benchmark fixtures do not
substitute for independent scientific graph histories.

## Separate E7 fixed-graph supplement

Implement CLI plan, validate, run, status, resume, audit, report. Plan
accepts explicit released native probe IDs, a read-only native root,
absolute isolated supplement path, seed policy, and frozen config. It
does not run, modify or rewrite native tasks. Verify canonical native
release and ledger against the local immutable source and native root,
the growth state header, code hash, all native artifact manifest
entries and expected paths. Verify native metadata identity, explicit
snapshot hash, ordered edges/shape, degree/connectivity; validate
payload digests if metadata is COMPLETE. A 10% BLOCKED_TRANSFER
snapshot is eligible for fixed transport with its missing ancestry
flag. Never admit unverified graph or blind inputs.

Plan stores a canonical header and task list with stable supplemental
IDs from immutable native release identity, source artifact hashes,
source policy/seed/IDs, scientific config and code dependency hash.
Same-source pairing across base/10 uses native baseline source IDs
chosen before observing corrected fields, with truly seeded uniform
draw. Keep central/peripheral source labels explicit. Freeze source
graph digest and metadata. No ancestry or growing-event metric. Run
requires the locally created supplemental manifest and its checksum,
not the native release as authorization. Development-only explicit
scope, family50, no wildcards and no new native release. Maintain
native frozen result IDs and paths.

Use an isolated namespace with immutable manifest, task file and
checksums, state/results/log/attempt areas. Atomic writes via same-dir
temporary file, fsync, rename, fsync directory. Use an exclusive
nonblocking lock for writer operations, stable result names and
attempt UUIDs. Verify input and result provenance on status/audit and
before reusing; base release/runtime hash mismatch, changed source
files, invalid state/result headers and checksum failures are explicit
stale/corrupt/blocked states. A retry preserves prior attempts and
result evidence by moving corrupt/stale records under attempt
history; no silent overwrite. If interrupted after result commit but
before state commit, recover only a result with its verified checksum,
task ID, config/code and source identity. Otherwise rerun that task
under a fresh attempt. No overwrite of successfully verified results.
Record resource and wall time, all checks, failure reasons.

Recovery tests on synthetic or copied small frozen inputs: stable ID
and manifest determinism, changed seed, source/config/code rejection,
corrupt state/result, interruption after result commit, conflicting
writer lock, native write/path containment denial and sealed ID
rejection. Real adapter dry run on a small h201 g3 native snapshot
only after full provenance verification; isolated output temporary
or explicitly named supplement. Verify old state/releases unchanged.
No automatic dispatch of large supplemental production queue.
