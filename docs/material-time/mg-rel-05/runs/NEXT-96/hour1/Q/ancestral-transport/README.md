# Resistance and distance between original vertices

The [reduction](PROTOCOL.md) gives exact electrical and shortest-path comparisons on the 174 vertices present just after the REC05 g3 intervention. All future descendants are replaced by their equivalent two-terminal weights. This avoids solving against thousands of new vertices separately for every source.

| Measurement | g3 long/short | g4 long/short | g5 long/short [99.583% interval] |
|---|---:|---:|---:|
| Mean old-cohort resistance | .5606 | .5410 | .5288 [.4902,.5663] |
| Mean old-cohort shortest distance | .7609 | .7270 | .7005 [.6613,.7395] |
| Original terminal resistance | .8103 | .8280 | .8248 [.7052,.9425] |
| Original terminal shortest distance | .9559 | .9753 | .9730 [.8277,1.1360] |

These geometric ratios average root log contrasts within each of 32 original histories. Intervals use 20,000 shared history draws, nominal 95% family coverage across 12 endpoints. All 64 root pairs show reduced mean old-cohort resistance and distance at each size. In contrast, the two original terminals show an increased resistance in 17 pairs and longer distance in 24 at g5. Thus the place at which we probe matters. Mean commute time for the same old-cohort source pairs has the same ratio as resistance because the edge count is identical. The relative change in the mean old-cohort resistance is larger than in the shortest distance.

The result includes h12 D, where the global spectral gap is lower with long links. Improving average commute or distance between these old vertices does not guarantee improvement in the slowest global mode. We selected no pairs on the basis of spectral outcomes. All 384 graph records, 24 independent full-graph solves with four sources each, and analytic motif and last-slot controls passed. Maximum relative error against full grounded solves is 3.08×10⁻¹². Distances agree exactly.

The passive two-terminal reduction relies on common births and slot order. Other graph ensembles, source cohorts and active growth require separate analysis. It is an old-cohort transport result. It does not show convergence of local dimension or a common physical clock.

Run `python reduce.py` with single-thread BLAS under the existing 3 GiB VM cap. [Results](summary.json) and [all graph rows](levels.csv).

## Prospective g6 size extension

The [forecast](G6-PROTOCOL.md) was fixed at 5e80014b before evaluating the new pairwise resistance and distance on the ARC-C2 continuation. Every generated edge array and birth stream agrees with the C2 records. Twelve independent full-graph checks, four pairs per graph, have maximum relative resistance discrepancy 2.38×10⁻¹¹ and exact distance agreement.

| g6 response | Long/short ratio | Simultaneous 98.75% interval |
|---|---:|---:|
| Mean old-cohort resistance | .53905 | [.50958,.57017] |
| Mean old-cohort distance | .70607 | [.67149,.74025] |
| Original terminal resistance | .78946 | [.68085,.90900] |
| Original terminal distance | .86218 | [.72803,1.01239] |

Both main forecast intervals are wholly below one, with all 64 root pairs agreeing in direction. The terminal distance interval still crosses one. At fixed M the g6 resistance improvement corresponds to the same ratio of mean commute times for the old cohort. It is not a prediction of each individual source, global gap or clock. The continuation draws are new, conditional on the same initial 32 paired starts.

[Code](g6.py), [all graph rows](g6-levels.csv) and [summary](g6-summary.json). Run `python g6.py` after the released C2 evidence is present.
