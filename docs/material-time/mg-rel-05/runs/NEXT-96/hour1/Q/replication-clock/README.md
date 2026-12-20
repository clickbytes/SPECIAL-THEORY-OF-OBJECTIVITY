# The independently grown geometry has a near-identity return clock

The [protocol](PROTOCOL.md) was fixed at 9c07d393 and code at 483bac0b. The training fit was committed at 4310396b before scoring. All 128 paired histories were regenerated from the separate A4r2 release, with matching graph, birth and tag digests for every evaluated arm. Each source cohort uses eight fixed source vertices per history. All heat, walk and wave training fits choose the factor one, with identified optima.

| Cohort and process | Normalized scoring loss | Simultaneous interval |
|---|---:|---:|
| Uniform, heat | .00003654 | [.000000012,.00008151] |
| Uniform, lazy walk | .00000334 | [0,.00000746] |
| Uniform, wave | .00029700 | [0,.00066839] |
| Original, heat | .011139 | [.008290,.014008] |
| Original, lazy walk | .007844 | [.005732,.010211] |
| Original, wave | .032580 | [.023595,.042307] |

The interval family covers 18 quantities using 20,000 shared whole-history percentile bootstrap draws of the 96 scoring histories, conditional on the fixed 32 training histories. All losses meet the .10 forecast. Since every fitted factor is unity, the common, process-specific and unity predictions are identical. There is no improvement over unity. The slow heat decay ratio on the scoring histories is 1.62009, while the corresponding wave frequency ratio is 1.27283.

The [independent audit](../../C/replication-clock-audit/README.md) verifies all 128 checkpoint hashes, all six training curves, 18 comparisons and 4,608 residual records. It independently rebuilt 24 boundary graph digests at the split ends and 16 scored curves. One post hoc sensitivity is important. History 107 contributes more than 99.8% of each uniform-cohort squared residual sum, and for its D root a single source near a changed edge dominates. At that source the signed eight-step lazy return difference is the exact fraction 269/1492992. The other seven sampled sources have zero such difference. This suggests that tiny uniform-cohort losses are strongly location-dependent and should not be read as an estimate of universal clock precision.

All results use graph-unit probe time and fixed graph operators. The full front diagnostics, growing-graph propagation, blind grammar transfer and physical time calibration were outside this return-only comparison.

Reproduction from this directory, in an isolated copy with A4r2 and C/archived evidence:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python clock.py train
python clock.py score
sha256sum --quiet -c SHA256SUMS
```

The recorded training and scoring files are immutable. Re-running in place validates existing record and input digests before reproducing summaries. The full record archive contains source positions, curves, gap values and timing. For a genuinely new numerical replay, use a copy and retain separate output records. Timing metadata can differ. The [audit command](../../C/replication-clock-audit/README.md) independently verifies the score and key graph reconstructions.
