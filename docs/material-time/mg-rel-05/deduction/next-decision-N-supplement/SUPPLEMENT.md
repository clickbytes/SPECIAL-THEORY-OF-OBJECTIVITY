# D01-R2 separate fixed-graph E7 supplement executable

20 December 2026. **Development-only executable and recovery evidence.**
The native MG5 release and its existing job IDs, state files, results,
ledgers and scaling.py remain unchanged. The source is current committed
STO revision 4c1429c151 plus the frozen [D01-R2 protocol](PROTOCOL.md).
This follows [D01-R1](../next-decision-N-correction/README.md), where
probability-mass and synchronized-wave semantics were calibrated.

## Evidence and executable

[supplement.py](supplement.py) provides plan, validate, run, status,
resume, audit and report for explicitly selected, released family50
native probe IDs. [native.py](native.py) verifies inputs independently
without changing native module paths or opening a new native worker.

The native release matches the immutable local release SHA256. The
local native validator checks its ledger union, protocol inputs, code
hash and source hashes. The external read-only source tree's ledgers,
inputs and runtime source bytes are also checked. A native growth
state must match the canonical ledger row, COMPUTED status and original
release code hash. Every file in its exact expected native artifact
manifest is checked against size and SHA256, including sequence and
metadata payload files. Dependencies of matched growth rows are
verified recursively. The state byte digest is checked again after
verification. The adapter checks snapshot shape, generation size and
edge count, native graph digest, exact ordered edge digest, connectivity,
source task and metadata identity, exact snapshot file digest and all
available complete metadata-array hashes. A 10% disturbance must
correspond to its verified base snapshot and preserve vertex degree.
A `BLOCKED_TRANSFER` ancestry sidecar can support fixed-graph transport
only. No ancestry or growing-event metric is output.

These controls validate the native archive as recorded and pin its bytes
for future reuse. They do not independently regenerate the full growth
history or apply cryptographic signatures to native state. An attacker
who could modify the native archive together with all of its manifest
hashes before the first intake could still create a counterfeit archive.
The copied growth state and new immutable supplement manifest are the
receipt of this intake.

The SHA256 task identity includes both the native probe graph and its
baseline source-reference graph, their native release/code and artifact
identities, deterministic seed words, exact source IDs, new config and
the supplement code/revision manifest. The native source identity is
separate from the corrected config/source-policy identity. The
supplement prefix `MG5-E7-D01-R2-` is distinct from native
`grow:`, `depth:`, and `probe:` IDs. It does not duplicate E5
growth, random-walk or spectral work. A future result join uses the
original probe ID and its separately verified E5 result.

Source policy samples one genuinely uniform vertex using a seed
dedicated to this supplement. Central/peripheral sites use the native
bounded deterministic rank computed on the baseline graph. All three
IDs are preserved across the paired base and 10% disturbance, with the
source reference explicitly recorded. The fixed graph field, heat
probability, wave centered energy and sampled arrivals use the earlier
scratch corrected solver. The output preserves prior amplitude and
half-step metrics in separate fields. A seed or code/config change
creates a different ID.

The manifest and task list are canonical JSON, pinned by SHA256 and
written into their own directory. A plan with identical input and seed
returns the same identity; different data or configuration cannot
rewrite an existing plan. The runner acquires an exclusive writer lock
and keeps every attempt separate. Results are atomically fsynced and
checksummed before a COMPUTED state is committed. A checksum-verified
result with absent or invalid final state is recoverable without
recomputing or changing the result bytes. Invalid state/result files
are retained in an attempt archive before a new attempt. A RUNNING
state without an active writer is an interrupted attempt. Native
input or manifest changes withhold admission. The writer never writes
inside the native tree or the source lab itself. The command's time
budget controls admission between tasks; it does not forcibly kill a
currently admitted task. Actual computation enforces one BLAS thread,
3 GiB VM, nice >=10, disk and system headroom. It runs one task at a
time.

## Native small development intake

The [archived command receipts](dryrun-evidence/) cover a real native
family50 probe, h201/root0/TD/candidate/q50/a25/b25/g3/10, with base
graph as its paired source reference. The native growth source was
verified against the original COMPUTED state and its full 54-file
artifact manifest. The disturbance's metadata status is
BLOCKED_TRANSFER, recorded as such rather than upgraded. This is a
real fixed-graph supplemental development result, not a native E7
release or physical finding. The exact archived source state is
[native-growth-state.json](dryrun-evidence/native-growth-state.json).
No held-out or blind data were opened.

| Command | Result |
|---|---|
| plan | One stable supplemental ID |
| validate | PENDING (verified inputs and sources) |
| status | PENDING |
| run | One COMPUTED result |
| audit | COMPUTED |
| resume | Zero recomputations, COMPUTED |
| report | COMPUTED |

Supplement ID:
`MG5-E7-D01-R2-aa0dde73d01647d531e002d0600d78f929409f788200da202609cd85ace9f842`.

The [archive](dryrun-evidence/archive/) retains manifest, task file,
state, full result, result checksum and attempt log. It is an evidence
copy, never a writable execution workspace. The native release remains
`MG5-PILOT-20261220-01`. The real intake was executed in an isolated
directory outside both the source and native trees.

## Integrity/recovery regressions

Eight tests in [test_supplement.py](test_supplement.py) passed. They
include an actual child process that exits without finalizing state
after atomically committing the result and checksum. The next recovery
preserves the result hash and archives the interrupted state. Further
tests cover a corrupted result and retained bytes, corrupt state,
missing checksum, wrong mass receipt even with recomputed checksum,
writer conflict, symlink archive containment, stable IDs and seed
changes, code/config mismatch, changed source identity, native
artifact mutation and wrong native state revision. An actual local
frozen ledger rejects family51, family52 and grammar C before graph
access. Synthetic disconnected/duplicate edge checks are included.

## Reproduction

From this directory use:

```bash
bash replay-supplement.sh
```

This checks all committed manifests and exact archived command/result
bytes and reruns the eight tests. For a live source verification and
real isolated replay, pass the read-only native MG5 output root and
an absent workspace directory on a separate disk-backed path:

```bash
bash replay-supplement.sh --native-root /path/to/verified/native/mg-rel-05 --workspace /path/to/new/e7-control
```

The replay records output in that new workspace and compares the
scientific result observation against the archived development result.
Timing, RSS and attempt ID are machine/run dependent. The explicit
root may differ from the original path provided the verified native
release and source artifact bytes match.

A broader supplemental candidate requires independent production-size
parity and resource evidence, full plan review and no collisions with
native task IDs. Family51/52, blind grammar C and any event-level
dynamics remain gated. The CLI has no native scheduler integration
and is not a replacement release for frozen MG5.
