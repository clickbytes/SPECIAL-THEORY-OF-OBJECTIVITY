# Exact local return agreement despite different relaxation rates

The [graph-distance argument](PROTOCOL.md) identifies vertices where a passive rewiring is invisible to every closed walk through a given length. The 192 archived REC05 pairs retain the same 20 differing edges at all measured sizes. The distance r from a source to the changed endpoints, measured using shared edges, agrees in both complete arms.

| Cohort | g3 fraction with identical 8-step return | g4 | g5 |
|---|---:|---:|---:|
| All vertices | 27.70% | 77.31% | 94.93% |
| Original 174 vertices | 27.70% | 45.33% | 58.51% |

For 16 lazy steps the g5 fractions are 81.86% and 37.32%, respectively. For 32 steps the fractions are 46.89% and 14.39%. These are mean guaranteed fractions over 32 paired histories with both roots. Additional sources may have equal returns despite lying within the distance threshold. Infinity values, if any, are retained in the histogram.

The source-specific heat bound can be much wider than the existing global 10/N trace bound. For g5 at unit-rate time 8 it averages 0.0620 over all vertices and 0.4274 over the original cohort. The global trace difference is at most 0.001607 for uniform vertex sampling because of the finite-rank change. Cancellation in the average and the spatial support bound describe different properties.

This supplies a mathematical reason to test early and late sources separately when comparing clocks. Even a strong change in the slowest global mode can leave all short return probabilities unchanged for most vertices. The exact agreement is an identity of return polynomials under the matched passive coupling, independent of solver tolerances. It does not imply equality of full distributions, first arrivals, wave energy or physical clocks.

All graph hashes, degree counts, sizes and distance identities passed. Dense polynomial checks on six archived g3 pairs and one synthetic equal-degree switch gave zero numerical discrepancy at supported moments through 16. The protocol is a secondary analysis, fixed before computing coverage. No new stochastic histories.

Reproduce with one thread:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python analyze.py
sha256sum --quiet -c SHA256SUMS
```

[Per-pair summaries](levels.csv), [histograms](distances.csv), [paired statistics](summary.json), [code](analyze.py).
