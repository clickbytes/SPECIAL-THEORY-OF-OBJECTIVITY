# E4–E7 resource envelope (planning estimate)

Status: analysis-only estimate from the release ledger, current implementation, and existing synthetic growth/cheap timings. No campaign probe outcomes were read or used in the estimates below. This file does not change runtime or admission settings.

## Ledger workload

The frozen ledger contains 7,872 E4-only growth tasks, all with `gmax=6`. It also contains 7,680 E5/E6/E7 probe jobs: 1,536 each at generations 3–7, with 768 `base` and 768 `10` jobs per generation. These counts describe scheduled jobs, not guaranteed measurements: E7 event replay is currently explicitly blocked by cost, and E6 tag ancestry on 10% rewires is blocked where ancestry transfer is not verified.

For the standard single-edge initial condition, graph sizes by generation are:

| Generation | Vertices n | Edges M | Probe jobs |
| ---: | ---: | ---: | ---: |
| 3 | 174 | 216 | 1,536 |
| 4 | 1,038 | 1,296 | 1,536 |
| 5 | 6,222 | 7,776 | 1,536 |
| 6 | 37,326 | 46,656 | 1,536 |
| 7 | 223,950 | 279,936 | 1,536 |

## E4 growth proxy

The available full-cheap synthetic g6 run took 3.969 seconds and wrote 1,202,075 bytes. Applying that per-task proxy to 7,872 tasks gives about 31,244 CPU-seconds (8.68 CPU-hours) and 9.46 GB of task output. Ideal wall times are about 4.34 hours at two workers, 2.17 hours at four, or 1.45 hours at six. Those are division-only estimates; they exclude contention, scheduler overhead, retries, and output filesystem behavior. The estimate assumes the current synthetic g6 cost represents E4 task variants adequately.

Existing synthetic growth measurements were 4.879 seconds / 191,828 KiB peak RSS for standard g7 and 14.108 seconds / 560,352 KiB for triangle synchronous g7. A full-cheap g7 fixture took 33.55 seconds, peaked at 484,008 KiB RSS, and wrote 6.75 MB. These measurements show that individual synthetic jobs fit the 3 GiB process cap. They do not predict aggregate throughput under contention.

## E5–E7 probe scenarios

No `scaling.job` g7 wall-time or peak-RSS benchmark is available, so probe timing remains unmeasured. The implementation uses bounded BFS, sampled random walks (`SOURCES=32`, `WALKS=32`, time checkpoints through 512), sparse normalized-Laplacian propagation, sparse eigensolving, and graph passes. It does not construct a dense n-by-n operator. Sparse propagation, eigensolving, and Python graph passes are likely cost drivers at g7, but their measured shares are unknown.

For a transparent scenario only, assume a g7 probe costs 30, 60, or 150 seconds and runtime scales linearly with vertex count. The sum of n across g3–g7 is 268,710, so the aggregate probe workload is 1,536 times the g7-equivalent cost across those generations. This gives:

| Assumed g7 seconds per probe | Total CPU-hours | Ideal wall at 4 workers | Ideal wall at 6 workers |
| ---: | ---: | ---: | ---: |
| 30 | 15.36 | 3.84 h | 2.56 h |
| 60 | 30.72 | 7.68 h | 5.12 h |
| 150 | 76.79 | 19.20 h | 12.80 h |

These are not forecasts. A single disposable synthetic g7 probe and a separate measured peak-RSS check are needed before choosing an admission rate. Prior host inventory reported 8 physical / 16 logical CPUs; treat that as a recorded host fact, not a guarantee of current available capacity.

## Output size and exact serialization option

`scaling.job` currently writes two integer arrays as JSON lists for every probe: the maximal-matching map and the ancestral birth-gadget map. Across the ledger, each map covers 412,738,560 vertex entries, or 825,477,120 integers across both maps. At approximately 5–8 bytes per integer including JSON separators, these lists alone imply roughly 4.1–6.6 GB of output. This is a material avoidable output cost, though not a demonstrated disk-capacity blocker. The E4 proxy adds about 9.46 GB. The previous filesystem snapshot showed 255 GB available; it should be rechecked before a bulk run.

An exact reproducible serialization optimization, if separately approved and frozen, is to preserve each current mapping rule, write the integer map in a compact int32/int64 NPZ sidecar, and put the map length, dtype, rule identifier, and SHA-256 in the JSON record. Consumers can verify the sidecar or reconstruct the map from the graph and rule. This changes output serialization and requires manifest/consumer validation; no runtime change is made by this estimate.

## Disposable benchmark recipe (prepared, not launched)

Run only after current numerical workers drain and resource headroom is checked. The fixture key below is absent from both ledger files. It also overrides the runner, probe, and tag-correlation RNG entry points with an independent scratch namespace, so no campaign family/history stream is used. All runner outputs are redirected to a fresh temporary directory. `run_task` creates a synthetic g7 graph and its verified base metadata; then `scaling.job` times one base probe. Preserve its printed key, graph hash, source hash, elapsed wall time, peak RSS, and scratch output size.

```bash
cd /home/ppotepa/git/labs/physics/STO-MGREL05-worktree/docs/material-time/mg-rel-05
SCRATCH=$(mktemp -d /tmp/mgrel05-e7-bench.XXXXXX)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
/usr/bin/time -v python - "$SCRATCH" <<'PY'
import sys, time
from pathlib import Path
import numpy as np
import mechanisms as m
import runner, scaling

scratch=Path(sys.argv[1])
task=m.Task(family=50, history=208, root=0, q=12.34, a=17.89, b=31.23,
            kernel='candidate', grammar='TD', schedule='uniform_edge',
            initial_graph='single_edge')
namespace=0xE705A11
def scratch_rng(*words):
    return np.random.default_rng(np.random.SeedSequence([namespace, *map(int, words)]))
def configure_scratch(task):
    m.mg4.run.core.rng=lambda model,history,stream: scratch_rng(1,model,history,stream)
    m.mg4.run.model_number=lambda family,model:model
    m.mg4.trap_audit.HERE=runner.HERE
runner.configure=configure_scratch
m.rng=lambda task,stream,diagnostic=False: scratch_rng(2,stream,int(diagnostic),m.grammar_word(task.grammar))
scaling._seed_words=lambda task,g,tag:[namespace,3,int(g),0 if tag=='base' else 1]
scaling._rng=lambda task,g,tag: scratch_rng(*scaling._seed_words(task,g,tag))
_tag_correlation=scaling._tag_geometry_correlation
scaling._tag_geometry_correlation=lambda n,edges,tags,seed=0,**kw: _tag_correlation(n,edges,tags,seed=namespace+int(seed),**kw)
runner.DATA=scratch
print('fixture_task_key', task.key, flush=True)
started=time.monotonic()
runner.run_task(task, gmax=7, metrics='cheap')
growth_seconds=time.monotonic()-started
started=time.monotonic()
record=scaling.job(task, 7, 'base')
probe_seconds=time.monotonic()-started
print('growth_seconds', growth_seconds, flush=True)
print('probe_seconds', probe_seconds, flush=True)
print('probe_status', record.get('status'), 'n', record.get('n'), 'm', record.get('m'), flush=True)
print('scratch_bytes', sum(p.stat().st_size for p in scratch.rglob('*') if p.is_file()), flush=True)
PY
```

Before launch, verify `task.key` is absent from `tasks.jsonl` and `tasks-addendum.jsonl`; if it appears, change only the fixture parameter tuple and recheck. This benchmark uses the actual runner and probe code but writes only beneath the scratch directory. The in-process RNG overrides are local to this one disposable interpreter. Do not copy fixture artifacts into campaign data.
