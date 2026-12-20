# G7-size synthetic exact BFS cache parity

**Status: completed synthetic scratch benchmark.** The preserved scaling runtime and campaign artifacts were not edited or read. The fixture is a deterministic synthetic cycle with seeded shortcut edges, sized to `N=223,950`, `M=279,936`; it is not an MG5 graph and carries no campaign outcome. Reference and cached bundles ran sequentially in separate processes with BLAS/OpenMP thread variables set to one and a 3 GiB `RLIMIT_AS` cap. No additional full scaling job was run.

## Exactness and timing

Both runs used source RNG words `[242244113, 223950, 77]`. Every checked value matched exactly: uniform source IDs, stationary source IDs, volume/return/MSD/SE arrays, q90 distance scale, final RNG state, ordered graph hash, and canonical output digest. The parity status is `BYTE_EXACT_PARITY`.

| Method | Wall time | `tracemalloc` peak | Reported `ru_maxrss` |
| --- | ---: | ---: | ---: |
| Reference | 191.817 s | 59,132,620 B | 1,259,028 KiB |
| Cached BFS | 81.065 s | 116,476,379 B | 1,259,028 KiB |

The cached bundle was 2.37× faster on this synthetic fixture. Its cache upper bound is 57,331,200 bytes (64 unique source distance arrays × N × 4-byte `int32`), while observed Python traced peak increased by 57.3 MB. This is one graph and one seed, not a release-level forecast.

The reported process peak RSS is exactly the same in both runs and in the earlier small benchmark despite different fixture sizes and traced peaks. Treat this `ru_maxrss` field as unvalidated and do not infer actual peak RSS from it. Both processes completed under the address-space cap, but a follow-up should compare with an external `/usr/bin/time -v` measurement before using RSS for resource admission.

## Reproduction artifacts

The harness is `benchmark_scaling_exact_g7_scratch.py`. The compressed graph and separate reference/cached outputs are under `scratch-exact-bfs/`; `comparison.json` stores the parity and resource summary. Each method output includes per-array dtype, shape, and SHA-256, full source IDs, RNG state, q90 scale, and graph file/edge hashes. The fixture graph SHA-256 is `30a72eb6c347bc07a6bf436bc30dadd060c970e53c63e98d7a5c2d0c57056501`; ordered edge SHA-256 is `9f4a528c64d83dd036a39dcc8e5bc1b5125e9376f3e94f8044a986c8cce5b216`.

```bash
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python docs/material-time/mg-rel-05/benchmark_scaling_exact_g7_scratch.py prepare --graph docs/material-time/mg-rel-05/scratch-exact-bfs/g7-synthetic.npz
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python docs/material-time/mg-rel-05/benchmark_scaling_exact_g7_scratch.py run --graph docs/material-time/mg-rel-05/scratch-exact-bfs/g7-synthetic.npz --method reference --output docs/material-time/mg-rel-05/scratch-exact-bfs/reference.json
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python docs/material-time/mg-rel-05/benchmark_scaling_exact_g7_scratch.py run --graph docs/material-time/mg-rel-05/scratch-exact-bfs/g7-synthetic.npz --method cached --output docs/material-time/mg-rel-05/scratch-exact-bfs/cached.json
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python docs/material-time/mg-rel-05/benchmark_scaling_exact_g7_scratch.py compare --reference docs/material-time/mg-rel-05/scratch-exact-bfs/reference.json --cached docs/material-time/mg-rel-05/scratch-exact-bfs/cached.json
```

This parity supports the cache implementation’s exactness on a g7-size synthetic graph and shows a material timing reduction. It does not justify a runtime change by itself. Full event ancestry metadata parity and an independently measured RSS report remain separate gates.
