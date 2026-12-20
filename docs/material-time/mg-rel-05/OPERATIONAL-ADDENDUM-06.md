# Operational addendum 06 — dispatch and sparse distances

## Measured effects

| Scope | Reference | Revised | Check |
| --- | ---: | ---: | --- |
| 100 simulated mixed dispatches, 17,680 released rows | 2.840 s | 0.0933 s | Same ordered IDs and simulated final counts |
| TD g7 scratch walk bundle, 223,950 vertices | 24.650 s | 4.264 s | Identical combined SHA-256 including final RNG |
| Linux process high-water memory during walk benchmark | 165,612 KiB | 237,476 KiB | Both below 3 GiB VM cap |

The scheduler now indexes the mixed lanes once, bounds candidate lists by available worker capacity and revisits dependency failures for changed states and their children. A priority queue preserves ledger order and propagates failures through reversed dependencies. Direct prerequisite and output rechecks before dispatch, release validation, exclusive writer locking and both full audits remain active. Standard and mixed paths use the incremental dependency scan. The model assumes a single writer as enforced by the scheduler lock. External edits to unrelated files can be detected later at dispatch or at the boundary audit.

The dispatch comparison uses simulated immediate completions, 600 simulated completed growth rows and no disk reads inside the mock workers. Both order hashes were `815ff3a64d5452cfe654f5340a463ef3312d4609874932e94fed57ee370d15be`. The real mixed CLI ran with zero admission budget and checked all 17,680 states, with 839 computed and 16,841 pending. The scheduler change is active on the next resume. The measured speedup applies to scheduling overhead alone.

The analysis prototype builds a sparse adjacency matrix once, computes unweighted distances one source at a time and shares int32 vectors across ball counts, walks and distance quantiles. Stationary draws reuse duplicate sources. Walk sampling still uses the original ordered neighbor lists. The preserved [scratch snapshot](scratch-probe-benchmark/manifest.json) has SHA-256 `4acf4225eb5510e4c62e8950846a81fbd09be26d215e490344cb8852b6420bc8`. Both scratch runs produced `56d60e4651734fe421c0f381e1dc71495eb1e2e9401af97aac7a17cd2fb4a620` for the arrays, source IDs, q90 and final generator state together. Linux VmHWM includes imports and graph setup. One timing per method under variable host load gives an illustrative comparison. The older cycle-plus-shortcuts benchmark used a different graph, implementation and timing instrumentation. Reproduce its original numbers at commit 53b61e58.

## Deployment and next priorities

The frozen scientific worker continues to use its original walk implementation. The sparse prototype requires full end-to-end equivalence and a versioned release before activation. At the observed 20.39 s saving, even a direct transfer to the earlier 717.44 s full g7 probe would save about 2.8% of its time. This scenario combines separate runs and does not measure end-to-end throughput.

1. Time relaxation eigensolves, propagation, distance calculations and graph contraction separately on the same TD fixture at g5–g7. Record solver residuals, iteration failures, wall time and VmHWM. Optimize the largest measured contribution first.
2. Share sparse operators and distances within one immutable snapshot. Require full output parity excluding timing, including masks, censoring, metadata, event ancestry and RNG. Keep historical and pilot denominators separate.
3. Compare longer admission windows with periodic progress snapshots to amortize full start and drain hashing. Retain the current four mixed and two historical workers until measurements justify a different limit. Avoid parallelizing BLAS inside workers.

## Reproduction

Run in this directory on Linux. The prior scheduler is imported from a temporary directory. The simulated benchmark rejects state writes. The zero-budget command uses the actual scheduler and its ordinary dependency checks.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
prior_dir=$(mktemp -d)
git show 53b61e58:docs/material-time/mg-rel-05/campaign_cached.py > "$prior_dir/prior_scheduler.py"
PYTHONPATH="$prior_dir" python -c 'import benchmark_dispatch as bench, prior_scheduler as prior; bench.scheduler=prior; bench.main()'
python benchmark_dispatch.py
python benchmark_native_walk.py reference
python benchmark_native_walk.py cached
python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 4 --budget 0
python -m pytest -q tests ../../../tests/test_e5_trace_independent_review.py
```
