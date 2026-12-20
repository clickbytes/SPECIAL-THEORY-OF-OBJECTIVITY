# REC05 · Independent audit of matched deletions

2026-12-20. The [design](../recovery05/PROTOCOL.md) specifies 32 paired
histories. This check reuses the same seeds and snapshots. It does not
supply an additional statistical sample.

[Independent selection](selection.py) enumerates unordered eligible pairs
by direct distance checks, shuffles them with the designated PCG64 stream
and uses undirected edge sets and breadth-first connectivity at each swap.
[Reconstruction](check05.py) uses the earlier independent [literal motif
growth](../recovery_review01/rec02_check.py) and [graph and gap checks](../review04/check04.py).
It checks the first feasible choice, rejection counts, endpoint records,
eight distinct vertices per block, five disjoint groups of four slots,
first-endpoint orientation, second-endpoint multiset and the local and
far involutions. It checks distances by Floyd–Warshall on the unmodified
g3 graph. Each replacement must be absent in that graph. All intermediate
graphs must retain degrees, simplicity and connectivity.

The [statistics check](stats05.py) works with paired log ratios. It
represents 20,000 shared bootstrap resamples by multiplicities and
computes all 100,000 sign rows in one matrix. The two-sided sign test
assumes null symmetry. A zero exceedance count implies a plus-one p
of 1/100001. Nominal 99% bootstrap bands have no finite-sample guarantee.
All decisions use the declared five-contrast Holm family.

## Reproduction

Run in this directory on Linux with the published REC05 records and the
earlier independent audit modules present.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python -m pytest -q test_check05.py
python check05.py
python stats05.py
sha256sum -c SHA256SUMS
```

[Three controls](test_check05.py) cover a separate synthetic history,
a repeated slot group and a local pairing mislabeled as far. Use
ordinary Python with assertions enabled. Numeric libraries may affect
last digits of independent Ritz values.

## Results

All [960 graphs](verified.json) agreed across 32 histories, two roots,
five arms and three checkpoints. The 1,280 additions per active arm
spanned original distances 2–4 (local, median 3) and 10–35 (far, median
14). Independent inverse iteration on 320 g5 graphs took at most 23
iterations. Maximum relative gap discrepancy was 9.17 × 10⁻¹² and
maximum residual was 9.99 × 10⁻¹² or less.

[Recorded gaps](recorded.json) and [independent gaps](independent.json)
produced identical sign exceedance counts, raw and adjusted p values and
decisions. Ratios below use the independent g5 normalized spectral gaps.

| Contrast | Ratio | 99% interval | Exceedances | Raw p | Holm p | Decision |
|---|---:|---:|---:|---:|---:|---|
| Far / local | 3.04833 | 2.62389–3.60760 | 0 | 0.000010 | 0.000050 | Increase |
| Far / control | 2.91607 | 2.52882–3.42302 | 0 | 0.000010 | 0.000050 | Increase |
| Local / control | 0.95661 | 0.87731–1.02918 | 17578 | 0.17579 | 0.52736 | Unresolved |
| Far / far passive | 0.99770 | 0.98838–1.00665 | 54157 | 0.54157 | 1 | Unresolved |
| Local / local passive | 0.99925 | 0.99465–1.00371 | 68004 | 0.68004 | 1 | Unresolved |

Matching the deleted slots preserves the far-arm increase. Partner
choice can also change cycles and bottlenecks, so the comparison cannot
identify a pure distance effect. The passive contrasts do not establish
equivalence. The audit supports the g5 comparison within this design.
Transfer to larger graphs and other grammars remains open.
