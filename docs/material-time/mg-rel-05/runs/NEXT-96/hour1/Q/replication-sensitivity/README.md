# The distance signal survives exact initial B and Z

A [post hoc sensitivity calculation](PROTOCOL.md) on the completed A4r2 128-history replication finds 30 histories where B and Z are exactly identical across all three g3 passive arms for both roots. The exact-Z and exact-B-and-Z subsets coincide. Every other history remains in the original primary analysis.

| g6 contrast | All 128 ratio | 30 exact-B/Z histories ratio [marginal 95% interval] | Positive histories in exact subset |
|---|---:|---:|---:|
| Middle / short | 1.2194 | 1.2565 [1.1817,1.3367] | 29/30 |
| Far / middle | 1.3074 | 1.2904 [1.1911,1.4079] | 26/30 |
| Far / short | 1.5942 | 1.6213 [1.4794,1.7963] | 30/30 |

At g6 there are 116 of 256 far/short root pairs with identical current B and Z. Since the edge count is common, their U values also agree exactly. Of these, 112 have a positive gap change. In the complete root-level data, the descriptive Spearman correlation of log gap ratio with U difference is −.099 for far/short, −.119 for middle/short and −.211 for far/middle. These root-level statistics are not estimates from independent 256-history samples.

The measured distance effect survives an exact initial scalar bridge match in this selected subset. Matching B and Z does not imply matching all bridge partitions, cycles, effective conductances or Fiedler cuts. The [smaller A4 pilot](../../A/A4/RESULTS.md) already contains examples even with identical full bridge partitions. The remaining question is which low-conductance cut or redundant path structure responds to the new links. The original replication decision is unchanged. This subset and its marginal intervals are descriptive and derived after the main sample was opened.

[All summaries](subgroups.csv), [counts](summary.json), [code](analyze.py). Run with `python analyze.py` after the A4r2 history files are present.
