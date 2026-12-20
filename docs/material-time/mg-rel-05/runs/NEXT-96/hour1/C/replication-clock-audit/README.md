# Two-cohort return audit · Unity selected, no gain over unity

All six training fits chose one. The short and far curves agree within
the 0.10 loss bound in this test. No fitted clock improved on using the
same probe time in both arms. One scoring history accounts for over
99.8% of the squared uniform-source residuals in each process.

This is an [independent recalculation](METHOD.md) of the coordinator's
[return protocol](../../Q/replication-clock/PROTOCOL.md), on the same
A4r2 geometry sample. No new histories, forecast or claim promotion.
The [seal audit](seal.json) checked the h1–32 training tree at
`4310396b46e0a7f7bf88c285d9fd3500d5489dc3` before scoring review.
It contained no scoring NPZ files. All committed training inputs and
the local evaluator matched. We found no leakage in the recorded split
or the reviewed training and scoring logic.

## Locked result

[Training checks](train-check.json) confirmed all 366 grid losses within
1.78e−15. [Scoring checks](score-check.json) verified the 96 held-back
histories, both roots, two arms, two source cohorts and four ticks. All
128 input hashes and corresponding growth-record metadata matched.
The largest difference across the 18 score estimates and their interval
endpoints was below 7e−18. Brackets are the nominal family intervals
across those 18 quantities. The uncertainty calculation conditions on
the selected training factors.

| Normalized return RMSE | Uniform over g6 | Uniform over original g3 vertices |
|---|---:|---:|
| Heat | .00003654 [1.19e−8, .00008151] | .011139 [.008290, .014008] |
| Lazy walk | .00000334 [0, .00000746] | .007844 [.005732, .010211] |
| Signed wave | .00029700 [7.63e−11, .00066839] | .032580 [.023595, .042307] |

All common-minus-separate and common-minus-unity losses are zero
by construction. The protocol's stronger improvement requirement fails.
The [4,608 signed residuals](signed.csv) are predicted short-arm value
minus observed far-arm value, reconstructed from the NPZ records after
verifying each row of the [prediction table](../../Q/replication-clock/residuals.csv).
Slow heat and wave ratios on scoring histories are 1.62009 and 1.27283.
The second is determined by the first through the square root. Short
returns cannot determine the long-time response from those numbers alone.

[Boundary checks](boundary-check.json) on histories 1, 32, 33 and 128
reproduced 24 control and paired graph digests including tags and births.
All 16 scored graphs agreed exactly with separate single-cohort calls
across the entire grid. This directly checks the implementation at both
ends of each split. The remaining records were verified by hashes and
statistics without repeating all growth trajectories.

## Additional sensitivity check

[Post hoc concentration analysis](sensitivity.json) showed that history
107 alone supplied 99.815% of the uniform heat squared error, 99.9997%
for lazy walk and 99.990% for signed wave. Only 32, 2 and 12 of the 96
histories respectively had any uniform residual above 1e−12 in magnitude.
That threshold screens numerical noise and has no inferential role.
For the original cohort, the largest shares were 10.37%, 15.24% and
13.14%, all in history 44. Every history remains in the score.

For history 107 root 1, source 23253 lies two common-edge hops from an
edited endpoint. The other seven uniform sources lie at least seven
hops away. The [closed-walk bound](../../Q/return-locality/PROTOCOL.md)
guarantees exact equality for those seven through tick 8. At tick 8,
[direct rational walk propagation](sensitivity.py) gives short minus
far return 269/1492992 at vertex 23253 and zero elsewhere among those
eight sources. The mean is exactly 269/11943936. That vertex also gives
a signed wave difference of .013880. Independent heat and first-order
wave exponential actions, together with the rational walk, agreed with
saved cohort means within 1.84e−15.

This concentration limits how precisely a tiny average error characterizes
all source locations. A useful next test would stratify sources by their
distance to the edit set before measuring returns, retaining each
stratum's population weight. The current [source cohorts](METHOD.md)
already show why sampling older vertices and sampling the whole graph
can yield very different sensitivities.

## Reproduction

From this directory use `bash replay.sh` with the C1 environment,
pytest and the Git training seal available locally. The script runs
serially with one BLAS thread and the 3 GiB VM cap. It verifies all
published hashes, checks source and split controls and recomputes
the summaries and selected graph replays. Numeric byte comparisons
may be sensitive to changes in FP64 libraries.
