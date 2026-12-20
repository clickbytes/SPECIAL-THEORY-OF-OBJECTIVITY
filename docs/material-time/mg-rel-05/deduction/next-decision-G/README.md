# G1-development — untreated cut library is insufficient to predict reversals

**MG5-G-DEV-20261220-01. Exploratory negative predictive result.** Competing untreated partitions substantially improve quantitative predictions over one selected partition, but the frozen minimum-conductance library fails to outperform the fixed external pilot distance means on the three A4r2 contrasts and detects none of the five paired far-versus-short gap reversals at g6. The small projected Rayleigh-Ritz model also misses these five. This closes the immediate archive-only test of G in the [coordinator decision plan](https://github.com/clickbytes/clickbytes/blob/651c2f8b6c59e4481ca94f8bd68be664708e16e1/physics/MIDDLEGROUND_NEXT96_DECISIONS.md). It motivates a revised forecast before spending a large rare-event sample.

## Design and evidence

The [frozen protocol](PROTOCOL.md) and [code](replay.py) were committed in e48c46d79b prior to the new readout. Existing [A4r2](../../runs/NEXT-96/hour1/A/A4r2/PROTOCOL.md) and [cut8pilot](../../runs/NEXT-96/hour1/A/cut8pilot/PROTOCOL.md) histories are reused as development archives. Original source commit aa0be4ccf9a2e67019d4bded891362b905517b30. All 128 A4r2 and 16 crossing-pilot records pass. Both roots, all fixed edits and their g3 graph hashes are reconstructed. No new growth stream, holdout, selection, or fresh measurement on g6 is admitted. Rootwise raw forecasts are in [forecasts.csv](forecasts.csv) and [summary.json](summary.json) gives the primary analysis.

All candidate cuts are determined on untreated g3. One cut is the minimum untreated-conductance partition from the first positive eigenvector sweep. Multiple cuts include all sweep prefixes of four positive eigenvectors and all untreated bridge partitions. Every candidate uses the pre-edit degree volume, which is invariant across these edits. Exact conductance ties choose the lexicographically first canonical membership bytes, after removing complements. Ritz uses eight untreated modes and the edited g3 operator; the g3 contrast column uses the full post-edit small-graph measurement as an additional retrospective comparator. Neither uses the treated g6 geometry. Historical distance predictions were fixed in the earlier A4r2 protocol using the excluded A4 pilot, and are applied unchanged.

## History-level predictions

The error is the square root of the mean squared difference between predicted and observed g6 log gap ratios, each first averaged over both roots of one history. Smaller is better.

| Cohort / contrast | Single cut | Multiple cuts | Ritz | Fixed distance mean | Exact g3 | No change |
|---|---:|---:|---:|---:|---:|---:|
| A4r2 middle/short | .42927 | .26395 | .25590 | .19774 | .18125 | .27927 |
| A4r2 far/middle | .85964 | .27214 | .25832 | .26086 | .22775 | .37158 |
| A4r2 far/short | 1.03210 | .38054 | .31403 | .26419 | .26527 | .53557 |
| cut8pilot high/low | .82474 | .35648 | .23394 | — | .17879 | .30635 |

For the cut8pilot, the original imposed cut gives RMSE .84929. One selected cut is a poor quantitative predictor in both cohorts. In the A4r2 far/short contrast the multiple-cut minus single-cut paired mean squared error is −.92041 (pointwise 95% resample interval −1.05869 to −.79124). However, multiple-cut minus fixed distance MSE is +.07502 [.03931, .11367], and multiple-cut minus measured g3 is +.07444 [.04331, .10994]. The multiple-cut excess over the fixed distance baseline is +.03057 [.01117, .05116] for middle/short and +.00601 [−.01814, .03097] for far/middle. Those last intervals address this retrospective archive comparison and do not establish equivalence.

The score gives a separate contrast for each endpoint. [audit.json](audit.json) additionally reports root-balanced squared-error scores with errors squared before averaging roots and separate root scores; its pooled estimates and difference intervals use 20,000 whole-history draws. The broad ordering remains visible rootwise, although the far/short root-balanced comparison now favors exact g3 over all other methods, and Ritz over the fixed means. Rootwise and history-average RMSE estimate different targets.

## Reversals and changing bottlenecks

| Contrast | Observed negative histories | Multiple cuts detected | Ritz detected | Exact g3 detected |
|---|---:|---:|---:|---:|
| A4r2 middle/short | 15 | 0 | 1 | 4 |
| A4r2 far/middle | 19 | 0 | 6 | 4 |
| A4r2 far/short | 5 | 0 | 0 | 1 |
| cut8pilot high/low | 9 | 1 | 4 | 5 |

A negative prediction must be strictly below the fixed numerical tolerance, so zeros count as ties. The multiple-cut forecast changes the minimizing cut between arms in 224/256 A4r2 far/short root pairs. Four of the five adverse histories have at least one such change (7/10 adverse root pairs). But cut switching is common even when the response is favorable. All A4r2 far/short adverse history numbers and point predictions follow.

| History | Observed g6 | Single cut | Multiple cuts | Ritz | Exact g3 | Exact g5 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | −.03660 | 1.40067 | .61050 | .19882 | .40630 | .13621 |
| 5 | −.10502 | 1.47919 | .22066 | .14706 | .13701 | −.03135 |
| 16 | −.03487 | .80472 | .00000 | .03429 | −.04031 | −.03924 |
| 118 | −.27166 | 1.40067 | 1.02213 | .60054 | .38313 | −.31127 |
| 120 | −.15786 | 1.09861 | .90458 | .89066 | .71720 | .01471 |

Even the measured g5 outcome, a later-prefix predictor with information unavailable to a g3 edit choice, misses histories 1 and 120. The earlier [size-transfer study](../size-transfer/README.md) addresses that distinct forecast time.

## Independent numerical and statistical checks

The post-readout [audit.py](audit.py) reconstructs all 288 root prefixes using the separate review04 Network implementation, independently computes dense generalized incidence eigenvalues on all 1,120 g3 graphs, checks exact edge hashes, confirms selected-cut crossings and Ritz bounds, and checks eigenvalue separation at the retained eigenspace boundary. The maximum relative difference in archived g3 gaps is 5.99e−13, and minimum relative boundary separation is .00651. No root rejects, missing data or failed archive checks occurred. The primary replay fails loudly on any graph/hash/spectral precondition violation, so a failed run cannot silently produce a smaller denominator. The optional audit supplements the frozen primary readout.

All 288 untreated graphs exhibit at least one exact potential value tie in the first four modes. Prefix ordering resolves these by vertex identity. Reversing all four mode signs changes neither the minimum-library conductance nor the single-cut conductance on any of the 1,120 graphs (zero maximum absolute log difference). This tests the observed ties, without guaranteeing solver-independent tie behavior on new graphs.

## Next decision and resource scope

The results favor computing the exact small edited graph and preserving a stronger geometric representation before testing any fresh history. Ritz is a promising numerical approximation when the exact g3 solve is unavailable, but it does not yet justify a classifier. Multiple-cut changes remain an interpretable diagnostic of possible transport bottlenecks, subject to the known dependence on finite partition selection. Neither the cut ratios nor the Ritz upper bounds imply corresponding inequalities between gap ratios at a later size. The original passive-control comparison still establishes that changing one fixed cut is insufficient as a general explanation.

A fresh experiment would freeze a revised predictor, use new proposed matched edits under both roots and unchanged distances/degrees/tags, power its continuous paired error against exact g3 and fixed means, and retain every missing witness and technical failure. A simple test of reversal detection requires substantial coverage. At 5/128 reversals the exact pointwise 95% occurrence interval is approximately .0128–.0888. With 32 new histories, the chance of no reversal is .279 at the estimate and .662 at the lower interval bound. These are binomial planning calculations supplied by the coordinator, not classifier power. Ninety percent occurrence probability for at least five adverse cases requires 203 histories at the point estimate or 623 at the lower bound. Independent confirmation requires a justified design before opening the reserved streams. Family 51/52 remains sealed.

## Reproduce

From this directory run `bash replay.sh`. Single thread BLAS, 3 GiB VM cap, small 174-vertex dense checks only. The wrapper checks frozen source and evidence hashes, executes the archived study in a temporary sibling directory and normalizes CSV line endings to LF and compares regenerated files to the committed evidence. The 12-second primary run and 26-second audit depend on CPU contention. No queue resources or production output directories are used.

Independent reviewer B verified the absence of g6 data leakage by construction, descriptive paired resampling, and the difference between history-average and root-balanced loss. The audit addresses the requested numerical and scoring sensitivity. See [SHA256SUMS](SHA256SUMS) for artifact identities.
