# Exact-length matching is difficult on a fixed bottleneck

The [archived feasibility search](PROTOCOL.md) required two orientations-preserving matchings of the same four original slots, with exactly the same four inserted lengths and different crossing counts on the untreated Fiedler sweep partition.

| Original distance band | Roots with a witness /64 | Paired histories /32 |
|---|---:|---:|
| 2–4 | 0 | 0 |
| 5–9 | 6 | 0 |
| ≥10 | 10 | 0 |

All sixteen witnesses were independently verified by BFS and exact common distance-multiset checks. The crossing contrast is two or four edges. Even where lengths match, the weighted bridge statistic can change. Six middle-band witnesses have relative Z spans from zero to 2.466; ten far witnesses range from zero to .698, with median zero. The search did not view a treated gap.

This bounded 50,000-proposal search failed to identify a complete paired design. It does not prove that no such rewiring exists. A more flexible design may require more slots, a different predeclared cut, or matching total length and nearby sorted lengths. Such a revision would need fresh feasibility checks before any new inference.

[All cells](eligibility.csv), [verified witnesses](witnesses.json), [summary](summary.json), [code](search.py). The seed is for archival combinatorial search only. Reproduce with `python search.py` using one thread.
