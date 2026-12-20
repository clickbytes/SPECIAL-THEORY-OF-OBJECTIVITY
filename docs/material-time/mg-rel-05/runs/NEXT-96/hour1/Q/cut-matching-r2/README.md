# A larger cut bank improves support but remains incomplete

The [revisions](PROTOCOL.md) retain the original graph and four-slot intervention. R2a relaxes the exact multiset to equal total length and sorted coordinates within one hop. R2b retains exact matching and permits a predetermined bank of low-conductance cuts derived from the first three nonconstant untreated modes.

| Revision | Short roots / paired histories | Middle roots / paired histories | Far roots / paired histories |
|---|---:|---:|---:|
| Original | 0 / 0 | 6 / 0 | 10 / 0 |
| R2a, near-exact length | 0 / 0 | 9 / 0 | 10 / 0 |
| R2b, cut bank | 4 / 0 | 21 / 5 | 32 / 8 |

All selected witnesses passed independent BFS, common deletion, crossing and distance checks. For the thirty-two far witnesses under R2b, median relative Z span is zero and twenty-one use the second mode's cut. The maximum Z span is .698. R2b improves design support but does not support a full paired distance-independent causal test. No treated outcomes were read.

The natural next design question is whether two disjoint four-slot blocks with opposite distance histogram differences can be combined to preserve exact length multiset across eight slots while changing total crossings. Connectivity of every intermediate switch must be checked. Retain the original failures and use new data only after separate feasibility.

[Results](summary.json), [all cells](eligibility.csv), [witnesses](witnesses.json), [replay](compare.py).
