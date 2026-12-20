# Engine 08 · g7 independent spectral cross-check

2026-12-20. The [first wave](wave1.json) and [second wave](wave2.json)
used the same two training fixtures as [Engine 08](../README.md).
Each ran TD root T and B root D concurrently through g7 at base and
10% rewiring. The [comparison](repeatability.json) found identical
reported gaps and matching non-gap digests, graph hashes and metadata
statuses in all 20 pairs. The repeat used the same streams and cannot
count as another independent history.

## Independent calculation

[Block iteration](block_check.py) regenerates both scratch graphs using
the same generator and checks their hashes. It then builds the generalized
problem (D−A)v = λDv from the edge list. It removes the constant direction
in the degree inner product, applies inverse iteration on a four-column
block using a shift of −2e−8 and extracts Ritz values in a D-orthonormal
basis. This implementation uses neither ARPACK nor the production
Laplacian constructor. Both solvers rely on sparse LU and floating-point
arithmetic. Each process runs under 3 GiB VM with one BLAS thread.

| Fixture | Tag | Iterations | Normalized residual | Relative gap difference |
|---|---|---:|---:|---:|
| [TD T](TD.json) | base | 10 | 7.83e−12 | 1.30e−10 |
| TD T | 10% | 11 | 2.95e−12 | 1.10e−10 |
| [B D](B.json) | base | 8 | 5.39e−12 | 9.42e−11 |
| B D | 10% | 8 | 9.51e−12 | 1.68e−10 |

All four checks passed the 1e−7 relative agreement, 1e−11 residual
and 1e−10 constant-mode overlap limits. The [tests](test_block_check.py)
also check the known gaps of a path and cycle. This is numerical evidence
for these four fixtures only. It cannot certify eigenvalue ordering on
every graph or release a new production implementation. A replacement
worker still needs release-pinned integration, failure recovery tests
and distinct provenance for earlier outputs.

Run in this directory on Linux. Write fresh results outside the archive.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
out=$(mktemp -d)
python block_check.py TD 0 > "$out/TD.json"
python block_check.py B 1 > "$out/B.json"
python -m pytest -q test_block_check.py
python compare.py
echo "$out"
```
