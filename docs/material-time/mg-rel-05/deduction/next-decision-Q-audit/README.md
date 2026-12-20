# Verified single-pass drained-window audit/report proposal

**Operational prototype.** The current manager invokes multiple complete
state scans for the audit and report commands, and native
`campaign.state(row)` hashes the runtime code when revision is omitted.
A prevalidated fixed revision and a single verified state visit per row
suffice to construct the same two reports for an immutable drained
snapshot. The proposed [routine](audit_once.py) invokes native state
validation and output checking; it does not weaken artifact hash checks.

The [prospective design](PROTOCOL.md) was frozen at 7fd9056db4. On 256
deterministically selected immutable completed native states from the
merged 8,099-task checkpoint (128 growth and 128 depth), every state
Git blob matched its pinned archive before and after each run. These
states list 5,559 artifact entries (203,028,347 bytes counted with
per-state multiplicity). Both methods invoke the native hash and output
checks. Result objects match exactly (256 checked, no errors), as do
all branch/status counts. The duplicate audit/report baseline visits
771 states per pair; the proposed path visits 256.

| Alternating order | Native audit + report s | One pass s |
|---|---:|---:|
| old then new | 3.33768 | 1.72444 |
| new then old | 3.35149 | 1.76640 |
| Median | 3.34458 | 1.74542 |

The median timing ratio is 1.9162 with one BLAS thread and 3 GiB VM cap.
It measures the fixed subset and a single audit+report pair, excluding
one-time release validation. It does not claim full-window throughput or
accuracy beyond native checks. Additional repeated native report work in
the current manager is outside the timing comparison.

The [raw receipt](benchmark.json) retains all 256 stable row IDs and
native state blob hashes, the frozen revision and both returned reports.
The [two synthetic tests](test_audit_once.py) retain stale/corrupt,
pending, blocked, failed, unverified and invalid-output statuses and
reject duplicate task IDs. First synthetic run encountered a test-only
assertion-rewriting difference in the textual representation of an
AssertionError. The independent control was changed to explicitly raise
AssertionError() as native Python does, preserving the real failure
semantics. Both tests then passed.

From this directory:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c SHA256SUMS
python -m pytest -q test_audit_once.py
nice -n 10 python benchmark.py --production /home/ppotepa/git/labs/physics/STO-MGREL05-worktree --output /tmp/new-audit-benchmark.json
```

The benchmark requires the same pinned completed native state files and
their verified artifacts. It refuses divergence and writes only the new
scratch receipt. Before manager adoption, verify full drained-window
parity and preserve the release validation, audit/report atomicity,
scheduler lock, fatal-state detection and independent E1 depth audit.
Do not reuse the status map across a mutable window. No existing manager
or production release was changed.

## Complete pinned native snapshot verification

The [full extension](FULL-ADDENDUM.md) at a44994e07f uses the immutable
closed-window catalog at 33696364c384d68cfc35598301498e87afdd8a5c.
The proposed [single-pass reader](full_snapshot.py) reproduced the
full archived audit and report objects exactly. It independently
rechecked all 8,268 canonical state blobs against the archived catalog
and validated 320,602 artifact entries (10,173,604,000 bytes counted
with multiplicity). All 9,412 absent canonical rows are PENDING at
that pinned historical snapshot, regardless of subsequent live
writer activity. Audit checked 8,268 with zero errors; all experiment
counts exactly equal the published native report. Total one-pass work
86.318 seconds under one BLAS thread and 3 GiB VM cap. This is measured
full-snapshot parity, without a new full legacy timing comparison.
The [complete receipt](full-snapshot.json) preserves coverage, hash,
runtime and the machine-dependent process peak.

Coordinator-only source replay (read-only native snapshot):

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
nice -n 10 python full_snapshot.py --production /home/ppotepa/git/labs/physics/STO-MGREL05-worktree --output /tmp/full-audit-replay.json
```

This prototype now has whole-window parity for one closed source
checkpoint. A manager update must still integrate the independent
E1-depth and gap screens, retain fatal-state handling/atomic reporting
and be introduced only with an operational handoff. Current supervisor
remains active and unchanged.
