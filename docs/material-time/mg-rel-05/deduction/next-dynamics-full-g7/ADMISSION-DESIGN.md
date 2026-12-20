# Distinct full-probe R3 admission design and exact coverage map

21 December 2026. **Planning artifact only.** All 7,680 original
released family50 shared-probe IDs are mapped exactly once.
No output from a native probe, native state, growth snapshot,
family51/52 or blind grammar was opened for the mapping.
The frozen native ledger, task IDs and release remain authoritative.

[Prospective mapping protocol](COVERAGE-PROTOCOL.md) and
[coverage_mapping.py](coverage_mapping.py) validate the immutable
local native release, source manifest and ledger union using the
native validator. [Full mapping](coverage-evidence/coverage.jsonl.gz)
is deterministic canonical JSONL compressed with fixed gzip time.
[Summary](coverage-evidence/coverage-summary.json) records raw and
compressed hashes and exact denominators.

| Coverage axis | Rows |
|---|---:|
| Total original shared-probe IDs | 7,680 |
| Each generation g3–g7 | 1,536 |
| Grammar TD | 3,840 |
| Grammar B | 3,840 |
| Base /10 per generation | 768 /768 |
| Native ledger IDs checked | 17,680 |
| Proposal collisions | 0 |
| Final task IDs admitted | 0 |

Every row has the original probe ID, canonical row SHA256,
dependent native growth ID and row SHA256, native release/code
digest, generation/tag, grammar, schedule, initial graph and a
distinct metadata-only proposal ID. The row lists every expected
input snapshot, graph status row and metadata header/payload path
for the full native-compatible probe (consecutive generations g3
through target, base source references for a disturbance).
Actual source artifact hashes are **unverified** in this metadata
projection. Final task IDs remain null. No fabricated source hashes
or native completion claims are introduced.

## Admission states and actual identity

After a separately audited drained native window, a released
explicit native probe ID may be considered for one of three
routes. Running writers must drain before selecting so that a
new release cannot race an already admitted old job.

- A verified **existing native result** keeps its native state and
  output. Reuse its compatible E5 measurements by reference.
  A separate versioned E7/E6 supplement may add corrected outputs
  under its own IDs, preserving the original artifact checksum.
- An **unopened native probe** with all verified growth inputs can
  be proposed for a distinct full corrected release. The original
  native task ID and PENDING state remain unchanged. The coordinator
  owns an explicit one-to-one routing ledger and scheduler admission
  decision, avoiding duplicate dispatch of old and new work.
- A missing source, invalid input, running/failed attempt or failed
  domain calibration is retained as a distinct held or unperformed
  candidate. Preserve all former native attempts and their status.

For the unopened-full route, use prior
[N03 NativeCatalog verifier](../next-decision-N-supplement/native.py)
to verify exact native release and task ledgers, terminal COMPUTED
growth dependencies, original runtime/code revision and every
native artifact SHA256 and size. Then independently verify all
consecutive graph snapshots, their ordered edges, graph digest,
metadata payload, degree/connectivity and 10% baseline identity.
Store all input refs explicitly, including native growth-state
digest and full manifest digest. Verify native input bytes again
before reusing or committing a result.

The draft's final_identity constructor rejects missing paths and
hashes, wrong family/grammar/graph identity, wrong growth-state
references, unpaired disturbance sources and inconsistent source
policy. The constructor requires per-input verified hash records
from this external native verification, rather than asserting
that its JSON argument alone proves file authenticity. The identity
contains the original native probe and growth row digests,
native release/code hashes, exact graph/metadata/snapshot refs
for every required input, original E5 random words and a new
baseline-paired E7 source mapping. Uniform source selection uses
a separately recorded seed sequence and actual source ID. Use
the verified baseline graph for central/peripheral source ranking
and keep those IDs paired across base/10.

The final MG5-PROBE-R3 SHA256 identity also pins the reviewed
release's actual code/config dependency manifest hash. A graph,
source, seed, or revision change necessarily creates a new task
ID. The proposal ID is only an immutable routing key. The
[test](test_coverage.py) confirms distinct stable final IDs,
identity sensitivity and rejection of missing or inconsistent
input hashes. Its small source refs are mocked intentionally for
a schema regression. No actual native release ID is minted.

## Compatible execution and safe scheduler boundary

The current scratch [full probe wrapper](full_probe.py) invokes
unchanged native E5/other E6/ancestry/growing functions, computes
corrected propagation once and supplies an independent gap index
reference. Its [stream code](stream_probe.py) retains legacy E7
amplitude/half-step/dt-halving compatibility fields at the same
source IDs, and new probability/synchronized-energy semantics
separately. The [bounded cache](bounded_cache.py) preserves
the scalar walk estimator and RNG order. The engineering parity
benchmark intentionally retains native source zero. A new
scientific source-policy release selects seeded uniform and paired
baseline sites explicitly. This changes the source-specific
propagation observables by declared design. The frozen original
probe output keeps its prior source semantics.

The scratch wrapper's exploratory ID, evidence receipt and
compressed result cannot impersonate any native campaign COMPUTED
state. No frozen scaling.py, task ledger, code hash, worker,
scheduler, or task path has changed. A new approved full-release
adapter still needs:

1. Native source verification and separate explicit candidate IDs,
   with source policy and scientific config frozen before computation.
2. A durable per-ID result/state/attempt namespace using prior
   [standalone supplement recovery](../next-decision-N-supplement/SUPPLEMENT.md):
   exclusive lock, fsync/atomic rename, result and state checksums,
   recover a valid result without duplicate compute, retain corrupt/
   stale attempts and verify graph/input digest at commit and resume.
   The current benchmark archive receipt is a scratch engineering
   artifact, distinct from this production state adapter.
3. Verified parity and resource receipts across each admitted
   grammar/schedule/initial graph/perturbation domain. The first
   B single-edge control passes; larger/unmeasured domains need
   their own finite checks. Numerical N02 relaxation references
   remain distinct from exact N03 endpoint certification. Faster
   fallback candidate admission requires independent numerical
   and exact calibration, preserving HELD cases.
4. An explicit admission manifest and scheduler switch outside
   the frozen ledger, owned by the coordinator. Stop selecting
   only the original unopened IDs mapped to the approved new
   release, after an audited drain. Preserve every old state
   and native outcome, and report native versus corrected
   counters separately (no double counting).

Start with one worker, one BLAS thread, 3 GiB VM cap, nice 10,
>=7 GiB MemAvailable, >=4 CPU headroom and >=15 GiB disk.
Measure actual wall time including graph/snapshot verification,
E5 MC, E6 gap, corrected E7, growing/ancestry and I/O bytes/RSS.
Path/triangle g7 inputs are larger than the tested single-edge
domain. Do not extrapolate its resource budget or time
unconditionally. Native E6 failed gaps remain explicit negative
outcomes. Exact endpoint certification cost is a separate stage
for calibration or index-critical tasks. A full corrected
release may avoid duplicate propagation cost on unopened IDs.
A supplemental E7 pass after a full old worker cannot.

Neither this mapping nor any benchmark authorizes a release,
changes native state, estimates a production ETA or opens held-out
scientific pools.

## Replay

From this directory:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c COVERAGE-EVIDENCE.sha256
python -m pytest -q test_coverage.py
scratch=$(mktemp -d)
python coverage_mapping.py "$scratch/new"
cmp coverage-evidence/coverage.jsonl.gz "$scratch/new/coverage.jsonl.gz"
cmp coverage-evidence/coverage-summary.json "$scratch/new/coverage-summary.json"
```
