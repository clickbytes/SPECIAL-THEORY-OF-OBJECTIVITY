# MG06 alternative — restricted local edge growth produces scale-dependent geometry

2026-12-19 · COMPUTED. [Frozen protocol](relational-growth-grammar-protocol.md) · [Code](relational_growth_grammar.py) · [All results](relational-growth-grammar-results.json) · [Analytic growth-schedule bounds](relational-growth-grammar-bounds.md). This is a restricted state-space mechanism, not a selection mechanism in the full fixed-size regular ensemble. Synchronous generation and asynchronous uniform edge selection are different rules; neither counter is a physical clock. The specified local gadget fixes branching and terminal geometry.

## Terminal scaling and independent control

All edge replacement cases preserve connectivity and the degree bound three. All synchronous terminal distances, effective resistances and vertex counts agree with exact analytical recursion within frozen tolerances. The path-only P control reproduces its exact exponent one under both schedules. The two branched rules fail the predeclared asynchronous same-exponent test.

| Gadget | Synchronous terminal exponent | Asynchronous slope mean ± SE (12 seeds) | Largest mean distance ratio async/sync | Gate |
|---|---:|---:|---:|---|
| Path P | 1 | 1.0000 ± 0 |1.0000| pass |
| Diamond D | .77371 | .42588 ± .03146 |.09155| fail |
| Dangling T | .38685 | .21289 ± .03265 |.29688| fail |

At n=6,222 (7,776 edges), D synchronous original terminal distance is 1,024; asynchronous mean is 93.75. Its diameter lower bounds from sampled sources average 191.08 vs 1,024 synchronous and mean distance approximately 82.11 vs 324.78. T synchronous terminal distance is 32 and asynchronous 9.5, but diameter lower bounds are 116 vs 90.5 and mean distances approximately 50.62 vs 39.70. Thus terminal length is not interchangeable with diameter or local volume growth. Asynchronous mean effective-resistance slopes are .36906 (D) and .21289 (T). These numerical slopes are finite regression diagnostics and are not estimates of asymptotic exponents without the separate derivation.

## Spectral diagnostic and next experiment

At n=1,038, D asynchronous plateau lengths are 5.5–5.625 octaves and plateau median d_s lies in 1.271–1.321 across all 12 replications. T asynchronous lengths 4–4.375 octaves and d_s 1.337–1.439. D/T corresponding synchronous durations are .75/.375 octaves. At the smaller n=174 D asynchronous lengths are 1–1.75 octaves while T varies .375–2.375; neither shows a stable cross-size two-octave pass. The path-only matched n=1,297 diagnostic is 9.625 octaves with no multidimensional physical geometry. Dense spectral statistics are unavailable at n=6,222 by the frozen computational limit; a separately preregistered stochastic trace follow-up examines that gate. An isolated plateau is not enough: the dangling-cycle model deliberately supplies traps and also exhibits a plateau. Require independent growth-size stability, transport and localization measures, and joint controls before MG06 is advanced.

For larger graphs distances are sampled using 32 uniform sources and two extra terminal sources for diameter lower bounds; source standard errors and all ball volumes are recorded. The reported mean-distance values combine the independent source sampling and independent growth replicates as documented in results. No result interprets either the graph edge or random-walk step as a calibrated physical length/time.

## Prior-art context

Recursive hierarchical lattices and diffusion exponents are established, e.g. [Melrose 1985](https://doi.org/10.1088/0305-4470/18/17/023) and [Fractal dimensions for iterated graph systems](https://arxiv.org/abs/2212.01987) (abstract-level relevant results), and graph grammars are known generative tools [Aguinaga et al.](https://arxiv.org/abs/1608.03192) (abstract-level). This experiment compares two growth schedules under the same bounded-degree terminal rules and must be interpreted within that literature. The restricted graph ensemble and fresh-vertex grammar are substantial physical assumptions. A common emergent causal cone and field dynamics have not been furnished.

## Reproduction

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 240 python relational_growth_grammar.py > /tmp/relational-growth-grammar-replay.json
cmp relational-growth-grammar-results.json /tmp/relational-growth-grammar-replay.json
```

Both calculations byte-identical. Protocol SHA `90eda74fdd69d1ad09fdb440bc7645a77113409023bb26fd9c5c1336c2878368`; code `bc6b0bc5070db2e608357ef6bd8a0902a950c9904dea02e69c7d081cf3d900a1`; results `6d216addac675e0840d4ec3ab294f0fab6b5a20b3a044db23836ae90e41e1a5f`. All graph and electrical controls passed. Distances at large n are estimates as declared.

**Decision:** synchronous reproduction was refuted for both branching models. Asynchronous geometry is a separate candidate with a preliminary spectral signal, deserving a new held-out spectral/transport screen, not reuse of the failed synchronous gate as a successful result.
