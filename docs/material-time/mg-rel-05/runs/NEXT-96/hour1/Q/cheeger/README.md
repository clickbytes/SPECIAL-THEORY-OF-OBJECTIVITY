# The bottleneck moves

The [cross-arm sweep](PROTOCOL.md) measured the low-conductance cut obtained by sorting each graph's normalized Fiedler potential. All 176 passive graphs and 112 root-pair comparisons passed the independent degree and cut counts. This sweep does not find the globally minimal cut in general. It uses each arm's already measured slow mode.

| Comparison at g5 | Same short-arm cut, long/short conductance | Respective own selected cuts, long/short conductance | Root pairs where own-cut conductance increased |
|---|---:|---:|---:|
| REC05 far/local | 12.641 | 2.967 | 63/64 |
| A4 far/short | 6.234 | 1.448 | 14/16 |
| A4 middle/short | 2.283 | 1.058 | 7/16 |
| A4 far/middle | 3.785 | 1.369 | 12/16 |

Ratios are descriptive geometric means over the root pairs. There is no new statistical significance criterion. For REC05 the short-arm cut gained conductance in all 64 cases. The respective far-arm cut has two or more boundary edges in 34/64 cases. Its degree-weighted overlap with the original selected cut averages .435 after taking the better orientation. A bridge-only description therefore misses many low-conductance regions.

The h12 D reversal is especially revealing. Its local-selected cut has 3 crossing edges and degree mass 7,393. In the far graph that **same partition** has 17 crossings. The far-selected cut has mass 7,682 and only two crossings, where the local graph had six. The far-selected conductance .00026035 is smaller than the local-selected .00040579 despite the original cut's sixfold improvement, consistent with the previously certified lower gap. This calculation does not establish that the new sweep cut is the unique cause of the slower mode.

A4 h2 D has identical bridge partitions across all three passive arms. Its short-selected partition goes from two to eighteen crossings in the far graph. Its far-selected partition goes from fourteen in short to six in far. The far-selected conductance .00083940 is above the short-selected .00026752, consistent with the 4.545 gap ratio. No bridge needs to disappear for these changes to occur.

[Full cut table](sweep.csv), [cross-evaluated partitions](cross.csv), [selected vertex memberships](selected-cuts.json), [summary](summary.json). The selected cuts and conductance identities are reproducible using `python sweep.py` with single-thread BLAS and the 3 GiB VM cap. The observations motivate a prospective intervention that changes redundant crossings of a fixed cut while keeping distance and bridge partitions comparable. They do not establish that the sweep or cut direction is a causal predictor.
