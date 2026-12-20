# MG5 full scratch probe and E6 convergence audit

This follows [addendum 06](OPERATIONAL-ADDENDUM-06.md) at b124d8b7. The
[profiler](benchmark_full_probe.py) exercises the frozen scaling job on
one preserved [TD fixture](scratch-probe-benchmark/manifest.json) at three
nested sizes. Only scratch data in a temporary directory can be written by
the job. No release hashes, queue entries or historical measurements changed.

## Measurements

| Size | Reference s | Fast s | Ratio | Ratio excluding E6 solver | RSS KiB ref → fast | Fast gap |
|---|---:|---:|---:|---:|---:|---:|
| g5 | 7.663 | 2.051 | 3.74× | 1.82× | 80,116 → 85,364 | 2.14483e-5 |
| g6 | 32.106 | 4.329 | 7.42× | 3.27× | 167,800 → 187,696 | 2.28793e-6 |
| g7 | 253.636 | 22.400 | 11.32× | 4.11× | 662,112 → 781,832 | 2.38841e-7 |

All three reference solvers failed after 501 iterations with zero converged
eigenvectors. On g7 that attempt alone took 168.3 s. Energy density and
the two radius summaries together took another 44.6 s. Peak RSS grew 18%
on g7. All three digest pairs passed, as did the archived g7 check.

[Raw records](full-probe-performance.json) include Linux process peak RSS
in KiB, library versions, nested timings (do not sum them), convergence
errors, eigenvalues, residuals and output digests. Wall time covers the job
including output, excluding setup and input verification. Each cell has
one run in a separate process on a shared CPU host with overlapping jobs.
Ratios are descriptive. No timing intervals, independent histories, GPU
measurements or campaign throughput estimates follow from these runs.

## What changed

The [scratch implementation](probe_acceleration.py) reuses the primary
immutable adjacency, sparse Laplacian, source distances and stable distance
orders. It vectorizes wave energy contributions with ordered endpoint
accumulation. Other snapshots fall back to their own graph operations.
Patches are scoped to a single job in a dedicated process. Do not share
this scope between threads or mutate its input. Memory grows with the
number of sources and sparse factor fill. Recheck peak memory on each
new topology before scaling concurrency.

The archived g7 outer COMPUTED flag masked a FAILED E6 relaxation.
The reference run uses the original smallest-magnitude ARPACK search.
The experimental calculation uses sparse shift-invert on the symmetric
normalized Laplacian. It targets the two eigenvalues nearest a negative
shift, checking connectivity, a null mode below 1e-12 in magnitude, a
positive gap and both residual norms below min(1e-10, gap × 1e-4).
Two starts (42 and 43) and shifts (−1e-9 and −1e-7) must agree within
1e-7 relative tolerance. They share the solver and operator. Independent
analytic [controls](tests/test_probe_acceleration.py) use paths and cycles
of sizes 3, 11 and 64, plus tiny, disconnected, solver disagreement and failure cases. A separate dense eigensolve checks a seven-vertex irregular graph.

The [comparison](compare_full_probe.py) requires identical SHA256 of
sorted JSON after removing elapsed_seconds, software_sha256 and the
separately reported E6.relaxation. This covers reported values, including
the snapshot hashes, without asserting bitwise equality of intermediate
arrays. The g7 digest must also match the archived probe. Event-level
dynamics remain BLOCKED_COST_NOT_RELEASED. Generation snapshots are a
different measurement. These gap values in graph units carry no H6 or
universality decision.

## Reproduce from this directory on Linux

Run in Bash with the Python stack recorded in the raw records. Sequential
replay avoids competition among profiler processes. Timings will vary.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
out=$(mktemp -d)
for g in 5 6 7
do
  python benchmark_full_probe.py "$g" reference > "$out/mg5ref$g.json"
  python benchmark_full_probe.py "$g" fast > "$out/mg5fast$g.json"
done
python compare_full_probe.py "$out" > "$out/comparison.json"
echo "$out/comparison.json"
python -m pytest -q tests/test_probe_acceleration.py
```

Before any release, repeat across perturbed graphs, both roots and other
grammars, compare against independent small dense spectra, bound memory
under concurrent workers and version the changed E6 method separately.
The original campaign remains paused. See [evidence hashes](PERFORMANCE-07.sha256).
