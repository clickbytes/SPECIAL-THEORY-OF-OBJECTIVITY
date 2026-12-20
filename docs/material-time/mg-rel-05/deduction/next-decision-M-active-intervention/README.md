# A controlled topology edit preserves a signed local source through growth

**Evidence status: exploratory positive direction in both registered g4 direct-source cells.** Among 64 attempted fresh histories, 63 passed matched selection in both roots (exact pointwise 95% feasibility [0.91599,0.99960]). One predeclared selection failed at the fifth block for history 48 root D. Its other root's valid data and the failed selection record remain published. There are 127 measured roots and no missing continuation jobs among feasible roots.

The [prospective protocol](PROTOCOL.md) was frozen at `204be52441` before generating fresh starts. The archived-only [one-block length benchmark](development.json), [degree-matched benchmark](development-degree.json), and [five-block benchmark](development-multi.json) informed feasibility. These three development stages use the same 16 known roots and no active continuation outcomes. The final five-block search finds the largest positive conditional topology forcing increment among sampled legal blocks. It matches all of the following between arms:

- Twenty identical deleted oriented slots, with eight distinct endpoints within each four-slot block. Both arms preserve every vertex degree and the complete original slot tag vector.
- At each block, identical multiset of (slot tag, inserted length measured on the untreated graph, inserted edge line degree).
- Connected simple graphs after every switch.

The resulting high/low names denote the initial neighbor-weighted T probability contrast. Among the 126 complete-root observations the mean signed integer N12 contrast is 17.1905, range 7–26, with paired-history pointwise 95% interval [16.3492,18.0079]. The initial active fractions are exactly equal. The candidate's initial T-birth probability difference is therefore ΔN12/(32×216)>0, and the balanced kernel's is zero. Matching these observables does not equalize every graph cut, bridge count, neighborhood or relation between edge degrees and tags.

## Registered g4 directional test

The direct source is the weighted contribution of 0.375Δδ to the conditional difference of T-birth probabilities, transported using the exact B,Z mean recurrences. It excludes the separate composition term 0.75Δx. Both roots are averaged per history. Two-cell Bonferroni Student intervals span a family error 5%.

| Quantity | Mean direct topology contribution | Simultaneous 95% interval | Decision |
|---|---:|---:|---|
| B/M | +0.000145456 | [0.000135089,0.000155823] | Positive |
| U | +0.00338160 | [0.00316453,0.00359868] | Positive |

The candidate direct topology influence persists through g4 across fresh histories with matched length, tags and degree statistics. The balanced direct source is exactly zero by symmetry. Balanced *realized composition* can still fluctuate on individual paired histories, so its integrated total source is not pathwise zero.

## Secondary g5 persistence and kernel contrast

| Quantity | Direct topology at g5 (pointwise 95%) | g3→g4 transported to g5 | g4→g5 contribution |
|---|---:|---:|---:|
| B/M | 4.95028e−5 [4.59381e−5,5.30476e−5] | 3.46994e−5 | 1.48034e−5 [1.30186e−5,1.65674e−5] |
| U | 0.00534369 [0.00504169,0.00564427] | 0.00499117 | 0.000352521 [0.000312131,0.000392942] |

The late interval shows continuing positive direct topology source beyond g4 rather than only the mathematical carry-forward of an early contribution. U is dominated by the early source after terminal weighting. All secondary intervals use 20,000 common whole-history resamples and are pointwise.

The candidate-minus-balanced integrated **total** source difference at g5 was +0.000367139 for B/M (pointwise 95% [0.000183938,0.000575886]) and +0.0138198 for U ([0.00808213,0.0205716]). In the independent ordinary REC05 transfer the absolute B/M source tolerance 0.000115828 was satisfied. The corresponding targeted-intervention result lies above that tolerance descriptively, and motivates a prospective challenge on fresh histories. The tolerance comparison was not a registered primary in this experiment.

The uncontrolled composition contributions remain much noisier than the direct source. The targeted arms can differ in their initial B,Z geometry. The g5 passive mean B/M contrast is +0.00007328, U −0.0402370, unlike ordinary REC05. The observed candidate B/M contrast +0.00006226 (pointwise 95% [−0.0005593,0.0006971]) and U −0.12139 ([−0.26939,0.02135]) remain unresolved. These are separate outputs. The direct-source mechanism finding does not establish a corresponding net geometric improvement.

## Audit and reproduction

[Full readout](summary.json), [per-history JSON and raw integer telemetry](history). Each history binds the frozen protocol hash and raw data hash. An independent auditor verified every complete and partial valid root's edit signature, connectivity, degree and tag controls, exact score increment, all endpoint source weights and primary intervals. The failed fifth block remains in the raw history 48 receipt and is reproducible with the fixed seed. The native candidate and direct bridge martingale checks ran through g4 on history 1.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c FREEZE.sha256
nice -n 10 python audit.py
sha256sum -c EVIDENCE.sha256
```

Off-ledger replay is available through `nice -n 10 python audit.py --replay`. The selection development artifacts can be regenerated via `python development.py --length-only`, `python development.py`, and `python development_multi.py`; they are not new active data. No main-campaign validation pool was used.
