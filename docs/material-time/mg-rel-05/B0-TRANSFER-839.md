# B0 training-grammar probe parity and omitted zero mode

**Scope.** Scratch observations for [B0](REMAINING-FLOW-839.md) at
a04867892a6ebadeddc9cfc38e8493800ab18d9a. No pilot jobs were admitted
by this benchmark. No family 51, family 52 or grammar C data were opened.
The [original probe comparison](OPERATIONAL-ADDENDUM-07.md) found an
explicit convergence failure on a larger fixture. Here a successful
reference return can also conceal a wrong gap.

## Design

The [harness](b0_transfer.py) regenerates a candidate under a separate
namespace 0xB0839A1, with the scratch parameter tuple 12.34, 17.89,
31.23 in percent units. History 208 is a task schema placeholder. The
code checks both ledgers for exact key collisions. Common random streams
pair both roots, TD and B, generations 3 and 4, base and 10% rewiring.
There is one growth stream family. Two reversed method orders repeat the
same cases, so the timings and counts are descriptive. No population
confidence interval follows from these repeats.

Each method run uses a fresh process and temporary directory. Job timing
includes the [frozen scaling job](scaling.py) and its output, excluding
growth and retrospective dense checks. Peak RSS covers the whole child
process. Disk usage is the sum of scratch file sizes after that run.
The [audit](b0_audit.py) compares SHA256 digests of the sorted JSON after
separating E6.relaxation and excluding elapsed_seconds and software_sha256.
Base metadata must be VERIFIED, perturbed metadata BLOCKED_TRANSFER and
event dynamics BLOCKED_COST_NOT_RELEASED. Thus parity also preserves
unavailable fields. Tests inject missing and duplicate cases, a changed
digest, a bad residual and a spurious null mode.

## Measurements

All 32 paired runs across 16 distinct graphs agreed on the reported
non-gap fields. The [audit result](b0-audit.json) records zero explicit
reference failures, yet 16 of 32 reference runs omitted the null mode.
These are exactly the 16 gap disagreements at relative tolerance 1e-5.
They cover seven of eight g3 graphs and the rewired B root 1 g4 graph.
Both repeats agreed. Maximum fast g3 relative error against dense truth
was 3.05e-13 or less. The largest fast residual over both shifts was
3.78e-16 or less.

| Method | Median job s | Peak child RSS KiB | Max scratch bytes |
|---|---:|---:|---:|
| Frozen | 2.215 | 66,992 | 528,912 |
| Experimental | 1.860 | 68,088 | 530,289 |

[Injected interruption](b0_recovery.py) at the final g3 base rename
left no partially visible result. A rerun after deliberately corrupting
the temporary file recovered both TD root 0 g3 outputs with matching
digests and gaps. All six audit regression tests passed.

On TD root 0 g3 base, the reference reported eigenvalues
0.0016126593115547356 and 0.0033283249997623035 and marked the second
as the gap. Direct symmetric dense diagonalization of the normalized
Laplacian gave 0.0016126593115547577 as the gap. The first eigenvalue
in the returned pair was already nonzero. Its companion had residual
4.62e-10, illustrating why residual checks alone cannot validate index
selection. The 10% case similarly reported 0.003732074365089316 against
0.001645441552370194. Dense validation is restricted to g3. At g4,
comparison uses the [two-shift sparse check](probe_acceleration.py).

## Interpretation and release boundary

Keep the original results. Flag a missing null mode even when the solver
reports success. Require a numbered amendment and separate evidence before
using a corrected E6 measurement. Neither the speed of these small jobs nor
accuracy on one growth stream establishes behavior on large perturbed B
graphs. A multiworker memory and interruption trial and larger transfer
tests remain open. No H6, universality or physical scale inference follows.

## Reproduction

Run from the MG5 directory on Linux. Use a fresh output path to preserve
the [raw records](b0-transfer.jsonl). Times, RSS and reference solver
behavior can vary with hardware and library versions. Reproduction checks
the substantive comparisons rather than byte equality of the timing log.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
out=$(mktemp)
python b0_transfer.py 4 > "$out"
python b0_audit.py "$out"
python b0_audit.py b0-transfer.jsonl
python b0_recovery.py
python -m pytest -q tests/test_b0_transfer_audit.py
```
