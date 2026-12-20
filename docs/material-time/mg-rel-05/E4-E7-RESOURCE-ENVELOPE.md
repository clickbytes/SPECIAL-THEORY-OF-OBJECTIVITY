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

These are not forecasts. A disposable synthetic g7 run has now completed: full-cheap growth took 22.314 seconds, followed by a g7 base probe taking 717.438 seconds wall time (the JSON record reports 717.281 seconds). It ran with one BLAS thread and the 3 GiB virtual-memory cap while two historical workers were active. The probe returned `COMPUTED` at n=223,950 and M=279,936 with verified metadata; growing snapshot dynamics was `COMPUTED`, while event-level dynamics was `BLOCKED_COST_NOT_RELEASED`. Peak RSS was 663,024 KiB (about 647.5 MiB), and the scratch fixture wrote 13,929,340 bytes across its files. The raw fixture and hashes are preserved in [scratch-probe-benchmark/manifest.json](scratch-probe-benchmark/manifest.json) and `scratch-probe-benchmark/artifacts/`.

If the measured 717.438-second g7 time is extrapolated linearly in n across the 7,680 scheduled probes, the estimate becomes about 367.2 CPU-hours, or 91.8 hours at four ideal workers / 61.2 hours at six. This is a rough planning scenario: it includes concurrent-load effects from two historical workers, comes from one standard single-edge graph, and assumes linear scaling despite mixed BFS, walk, sparse propagation, eigensolve, and serialization costs. It is not a forecast of the full campaign. The earlier 30–150-second rows remain sensitivity scenarios and are optimistic relative to this measured run. Prior host inventory reported 8 physical / 16 logical CPUs; treat that as a recorded host fact, not a guarantee of current available capacity.

## Output size and exact serialization option

`scaling.job` currently writes two integer arrays as JSON lists for every probe: the maximal-matching map and the ancestral birth-gadget map. Across the ledger, each map covers 412,738,560 vertex entries, or 825,477,120 integers across both maps. At approximately 5–8 bytes per integer including JSON separators, these lists alone imply roughly 4.1–6.6 GB of output. This is a material avoidable output cost, though not a demonstrated disk-capacity blocker. The E4 proxy adds about 9.46 GB. The previous filesystem snapshot showed 255 GB available; it should be rechecked before a bulk run.

An exact reproducible serialization optimization, if separately approved and frozen, is to preserve each current mapping rule, write the integer map in a compact int32/int64 NPZ sidecar, and put the map length, dtype, rule identifier, and SHA-256 in the JSON record. Consumers can verify the sidecar or reconstruct the map from the graph and rule. This changes output serialization and requires manifest/consumer validation; no runtime change is made by this estimate.

## Disposable benchmark recipe

The recorded invocation used a fresh `/tmp` directory, the 3 GiB cap, and BLAS threads set to one. The reusable harness in [run_scratch_probe.py](scratch-probe-benchmark/run_scratch_probe.py) fails closed unless the root is an empty direct child of `/tmp`, the exact Task is absent from both ledgers, and all emitted files remain under the scratch root. It overrides runner/core, diagnostic perturbation, probe, and tag-correlation RNG entry points with a dedicated scratch namespace. The ancestry summary has a separate fixed `default_rng(0)`, documented in the manifest; this does not reuse any campaign stream. The probe runner creates the graph and metadata before calling `scaling.job`.

Run only after current numerical workers drain and resource headroom is checked:

```bash
cd /home/ppotepa/git/labs/physics/STO-MGREL05-worktree/docs/material-time/mg-rel-05
SCRATCH=$(mktemp -d /tmp/mgrel05-e7-bench.XXXXXX)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python scratch-probe-benchmark/run_scratch_probe.py "$SCRATCH"
```

The first attempt exited before Python because `/usr/bin/time` was not installed. The second stopped in the harness because `trap_audit.HERE` pointed at the code directory instead of the scratch root. The successful run set it to the scratch root; these attempts wrote no campaign files. Do not copy fixture artifacts into campaign data.
