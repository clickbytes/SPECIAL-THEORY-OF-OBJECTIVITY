# Synthetic exact BFS and event-slot optimization prototype

**Scope.** This is a separate synthetic-only prototype. It imports the pinned `scaling.py` only as a read-only reference, and makes no edit to it or to campaign outputs. Tests use synthetic cycles, stars, paths, and synthetic event-slot sequences only.

## Exactness checks

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_scaling_exact_optimizations.py
```

Result: **11 passed**. The checks compare:

- FIFO `deque` radius counts with the existing list-queue `_ball_counts` byte for byte.
- Cached BFS distance arrays with `_distances` byte for byte.
- Full source/volume/walk/stationary/q90 result arrays and the final RNG state with the current helper sequence byte for byte, using the same `SeedSequence` and unchanged scalar walk draw order.
- A preallocated swap-delete event-slot implementation with `_event_parent_tree` byte for byte for zero, 10, 80, and 250 synthetic events, plus invalid-index rejection.

The cached walk pipeline reuses distances for the exact same source IDs: uniform source BFS arrays serve radius counts, uniform MSD, and q90 distance; after the unchanged uniform walk draws, stationary sources are drawn at the same RNG position and their unique BFS arrays are cached for stationary MSD. No walk RNG call is added, removed, or reordered.

## Small synthetic timing/RSS run

The one-method-per-process benchmark used an unweighted star with **N=1,024, M=1,023**, 32 uniform source IDs, 32 stationary draws, fixed source RNG `SeedSequence([0xE705A11, 1024, 77])`, and the same 512-step walk horizon. Graph edge-array SHA-256: `05d93d69a4a84271b3b02e520ca0c5751e0f966a6c7a604ecc83a6496c8b7d9a`. The result hash includes every output array, distance scale, and terminal RNG state.

| Variant | Wall seconds | Python traced peak bytes | Process peak RSS KiB | Canonical output SHA-256 |
| --- | ---: | ---: | ---: | --- |
| Reference | 11.450585 | 279,729 | 1,259,028 | `d4c12f5d7ddaaa1081af53b9801c044b4150eaca15b5f5a58f993b33622208cd` |
| Deque queue only | 11.333067 | 279,628 | 1,259,028 | `d4c12f5d7ddaaa1081af53b9801c044b4150eaca15b5f5a58f993b33622208cd` |
| Shared BFS cache | 9.495918 | 494,497 | 1,259,028 | `d4c12f5d7ddaaa1081af53b9801c044b4150eaca15b5f5a58f993b33622208cd` |

On this small star control, queue-only timing was essentially unchanged. Shared distances reduced this end-to-end source/volume/walk/q90 slice by about 17% in one run, while its traced Python allocation peak rose by about 215 KiB. RSS is the process high-water mark including NumPy/SciPy imports and cannot resolve per-method graph memory at this size. These measurements are not a g7 forecast; walk-loop time remains in all variants, and the benchmark does not include propagation, ARPACK, tag-correlation, coarse-graining, or serialization.

Reproduce each result in a fresh process:

```bash
python docs/material-time/mg-rel-05/benchmark_scaling_exact_optimizations.py --method reference --n 1024
python docs/material-time/mg-rel-05/benchmark_scaling_exact_optimizations.py --method deque --n 1024
python docs/material-time/mg-rel-05/benchmark_scaling_exact_optimizations.py --method cached --n 1024
```

## Event-slot fallback

The current `_event_parent_tree` does a shrinking NumPy slice and a six-entry concatenation per event. Its event loop can copy a quadratic number of slot entries in the worst case. The prototype keeps a preallocated capacity of `n_edges`, an active length, and performs the exact swap-delete and six appends in place. The tests establish exact parent-array parity on generated valid event-index sequences. No performance claim was measured for this helper.

Before a runtime change, verify parity on full event metadata (not only synthetic index sequences), including parent event array, ancestry summary, output hashes, and failure statuses. The implementation must preserve append/removal semantics for every valid event slot and fail on invalid indices exactly as the reference does.

## Limits

- Distance cache uses full BFS arrays, while `_ball_counts` stops after radius 256. For high-diameter graphs this can do extra work; a bounded cached BFS with the same radius cutoffs may be preferable. The present prototype establishes exactness and a small-control timing only.
- Shared cache covers exact source-ID reuse among volume counts, walk MSD, and sampled distance scale. `propagation._source_vectors` uses a different deterministic source set and is not included; it could share only overlapping source IDs if a graph-local cache is threaded through those callers.
- No optimization was applied to pinned code. Any runtime change needs a separate amendment, independent code review, g7-size synthetic parity, stage timings, and resource-controlled benchmark.

## Prototype hashes

- `scaling_exact_optimizations.py`: `dcfe3e53ae738f2c9526a41bd75810808ff90a5097c0c10c49d5232386a4ee69`
- `tests/test_scaling_exact_optimizations.py`: `aba909701f0c57a2c7e5ee239c4dea5c8d5fc15f29db883ccd3fada08bba826f`
- `benchmark_scaling_exact_optimizations.py`: `cdedbab77b9e89afd20ec3d4568ae5a6c8f105342e6ef69bd23ce4387e50c5a6`
