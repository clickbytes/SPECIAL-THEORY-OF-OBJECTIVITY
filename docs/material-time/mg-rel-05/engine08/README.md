# Engine 08 · isolated two-worker rehearsal

The [earlier paired experiment](../B0-TRANSFER-839.md) demonstrated silent
omission of the zero mode in the frozen E6 gap. This rehearsal keeps the
[original solver](../scaling.py) as a diagnostic comparator. It cannot
certify a production release or change the campaign ledger. No family 51,
family 52, held-out grammar C, live state or worker output was consumed.

## Design

[Pair launcher](pair.py) starts two simultaneous disposable processes per
wave under a hard 3 GiB virtual limit per process, with one BLAS thread.
Each wave regenerates the [B0 scratch fixtures](../b0_transfer.py), TD
root T and B root D at g3–g6, base and 10% rewired. Only the scratch trial
module installs the accelerated helpers. It runs in a dedicated interpreter
since the benchmark redirects module globals. Input collisions with the
pilot ledgers are rejected before growth. Growth, imports, repeated
snapshot construction, dense g3 checks and process teardown contribute to
pair wall time. Individual timings measure just the probe job. No warmup
or randomized order here. Earlier B0 small controls reversed order.

[Verified alternative](verified.py) checks for connected simple graphs,
analytic null vector sqrt(degree / sum of degrees), its residual below
1e-12 and overlap with the computed zero mode within 1e-10 of unity.
Leakage into the positive mode must be below 1e-8 and the two-vector Gram
error below 1e-10. Each of two deterministic shift-invert starts checks
both original-operator residuals below min(1e-10, gap × 1e-4) and zero
eigenvalue magnitude below min(1e-12, gap × 1e-4). Both gaps must exceed
1e-12 and agree within relative tolerance 1e-7. The starts share a solver.
Only g3 has an independent dense control for this exact fixture.

Reject unsupported shape, missing process cap, insufficient available RAM
or insufficient virtual space. The additional sparse-work allowance per
worker is 128 MiB plus 4,096 bytes per vertex and 256 bytes per edge.
Require 5 GiB system reserve plus two such allowances. This is a heuristic
preflight. It cannot bound LU fill, concurrent unrelated allocations or the
earlier probe stages. An allocation failure returns FAILED if catchable.
Use separate child processes for containment.

## Replay

From this directory on Linux, using the Python libraries in the receipt,
run the following. Choose a fresh directory per trial. Publishing twice
checks repeatability. Partial files or a conflicting receipt stop replay.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
out=$(mktemp -d)
python pair.py reference > "$out/reference.json"
python pair.py fast > "$out/fast.json"
python sidecar.py "$out"
python sidecar.py "$out"
python -m pytest -q test_engine08.py
sha256sum -c SHA256SUMS
```

[Sidecar](sidecar.py) requires exactly 16 paired keys and verifies the
reported output digest excluding elapsed time, software hash and the
separately scored E6 relaxation. The [receipt](receipt.json) binds both
input files and local source versions at audit time. Run immediately in
the same environment with unchanged sources. It records edge hashes,
diagnostic status and method version without modifying frozen records.
The full [reference](reference.json) and [alternative](fast.json) records
include timings and resource measurements. A combined resident estimate
sums both child RSS values every 25 ms via Linux procfs. Shared pages may
be counted twice, short peaks may be missed and launcher memory is excluded.
Summing the two separate worker high-water marks provides an upper check
on the sampled sum. No GPU was used.

## Observations on 2026-12-20

| Two simultaneous workers | Reference | Verified alternative |
|---|---:|---:|
| Pair wall seconds | 245.073 | 24.628 |
| Sampled combined RSS peak, KiB | 337,596 | 353,764 |
| TD worker peak, KiB | 172,440 | 202,356 |
| B worker peak, KiB | 170,752 | 193,120 |
| Scratch bytes across workers | 9,106,153 | 9,124,903 |
| TD g6 base and 10% seconds | 118.71 / 90.29 | 4.99 / 3.91 |
| B g6 base and 10% seconds | 118.74 / 90.27 | 4.83 / 3.70 |

All 16 graph and non-gap digest pairs matched. The reference failed all
eight g5–g6 relaxations and four smaller calls lacked the null mode. Its
other four calls passed the comparator's null and gap-agreement screen.
All 16 alternatives passed both shifts. Largest mode residual 3.73e-16,
maximum relative gap error versus dense g3 across four cells 1.90e-13.
All 11 focused tests passed, including bad graph, omitted null, simulated
memory failure and corrupted-receipt rejection.

The 9.95× elapsed ratio includes the reference solver's failed attempts.
Combined sampled RSS rose 4.8%. These are single paired waves under variable
host load. They do not predict production throughput. The topology and root
vary together. Rewired metadata remains BLOCKED_TRANSFER and event dynamics
remain BLOCKED_COST_NOT_RELEASED. Retain the frozen solver and separate
evidence until independent g5–g7 accuracy, repeated concurrent g7 cost,
failure recovery and a numbered runtime amendment are reviewed.
