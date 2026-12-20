# D839-S1 — Synthetic trace selection follow-up

2026-12-20. The [D839 negative control](REVIEW.md) remains reproducible
against the original worker. The new [strict module](../e5_trace_synthetic_strict.py)
wraps the original synthetic entry points without modifying the pinned
worker or routing production jobs through it. Import this wrapper explicitly
for new synthetic checks. Calling the old entry points directly still
bypasses this new gate.

The strict check reconstructs the Cartesian product of eight histories, two
roots, five generations and two grammars. It rejects duplicate or malformed
keys, a mismatched row ID, a false claim of completeness or any deviation
from fixed task conditions. A nonempty proper subset requires both a truthful
incomplete flag and an explicit boolean test opt-in. Before the first output,
it rebuilds the entire manifest from synthetic source snapshots and compares
the canonical bytes, including costs, caps, checksums and row counts. The
worker rechecks each selected source at use. This requires local snapshot
access and an extra read of every input, including for single-row replay.

The [24 new tests](../tests/test_e5_trace_synthetic_strict.py) and 16 original
worker tests passed. Positive controls verified a complete 160-key set,
executed one row from it, ran a one-row partial synthetic set and checked
restart in both cases. All test keys reuse a small synthetic cycle.
The rehashed one-row manifest claiming completeness was rejected both
with and without partial opt-in. Further negatives covered row substitution,
duplicate keys, malformed types, altered cost totals, source checksums,
scope and selection. Invalid later rows prevented earlier output.

Run from the MG5 directory on Linux.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c e5-trace-scratch-d839/selection.sha256
python -m pytest -q tests/test_e5_trace_synthetic_strict.py tests/test_e5_trace_manifest_worker.py
```

This closes the selection flaw only on the opt-in synthetic path. Trusted
local fixture paths and trustworthy labels are assumed. No production
authorization, large-input performance test, scientific result or change
in trace release status follows. Threshold calibration, thread and time
enforcement, resource-scale testing and production provenance remain open.
