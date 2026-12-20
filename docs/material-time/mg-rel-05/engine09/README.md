# Engine 09 · Isolated resumption rehearsal

2026-12-20. Starting from 18e09f8e, the [runner](isolated.py) exercises
the [Engine 08](../engine08/README.md) verified probe writer for two
fixed TD root-T g5 scratch jobs. They use the B0 namespace, a non-ledger
candidate tuple and the base and 10% rewired inputs. This harness rejects
a changed [reference receipt](../engine08/receipt.json) and uses the
original scratch generator's ledger collision check. It accepts no task
definition, graph, family or release argument. Each invocation is a
dedicated Linux process because the B0 generator binds process globals.
BLAS is single-threaded and address space is capped at 3 GiB.

## Rehearsal

The [recovery test](rehearse.py) produced [the recorded log and validated
diagnostics](rehearsal.json). SIGKILL after the second start left exactly
one published cell. Audit detected the missing cell. Resume regenerated
the input fixture, retained the first file byte for byte and computed
only the second probe in 3.677 seconds including startup. Repeating the
command returned two verified hits in 0.690 seconds with unchanged file
modification times. Truncating the base record caused audit rejection.
The next run preserved that file in quarantine, reused the second cell
and recomputed the first in 3.681 seconds. The final audit passed both.
Times are single observations on a shared host.

| Input | Gap | Probe seconds | Metadata |
|---|---:|---:|---|
| Base | 2.2760424993e-5 | 2.308 | VERIFIED |
| Rewired 10% | 2.0165957588e-5 | 2.304 | BLOCKED_TRANSFER |

Both non-gap scientific digests match the pinned receipt. Each gap
passed the two-shift audit, input edge hash and 1e-7 relative agreement
with the prior Engine 08 estimate. These are repeatability checks on
the same two fixtures. Metadata transfer for rewiring and event dynamics
remain unavailable. No E6 release or scientific decision follows.

## Reproduce from this directory

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c SHA256SUMS
python -m pytest -q test_isolated.py
python rehearse.py
```

For manual use, capture the generated scratch token and run these commands
from the same shell. The cache remains in a private directory under /tmp.

```bash
token=$(python isolated.py init)
python isolated.py run "$token"
python isolated.py audit "$token"
python isolated.py run "$token"
```

The [15 focused tests](test_isolated.py) include path rejection, symlink
refusal, anchor failure and the archived receipt. The worker locks the
directory, stores a self-hashed envelope using fsync and atomic replacement,
then validates readback. IDs bind code and ledger hashes, solver version,
runtime versions, namespace and fixture identity. A changed runtime gets
different IDs. Audit reads only the two expected entries. Partial temp
files are never cache hits. A killed run can leave private staging files
until the scratch directory is removed. File validation assumes a trusted
local user and does not defend against an adversarial concurrent owner.

## Remaining release work

The current allowlist intentionally supports these two scratch cells only.
A production adapter needs a new reviewed release binding scheduler IDs,
artifacts and input versions, a durable attempt log, a policy for terminal
failures, controlled cleanup of abandoned staging files and tested recovery
inside the coordinator's resource and lock model. Additional tests should
cover concurrent submissions, process loss during publication, full disks,
and independent numerical checks on more topologies. No production worker,
holdout or scheduler state was opened by this runner.
