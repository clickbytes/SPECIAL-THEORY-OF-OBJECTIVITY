The evidence leaves universal geometry open, but long shortcuts consistently increased the normalized spectral gap even with identical deleted edges.

## What changed on 20 December 2026

[REC04](recovery04/PROTOCOL.md) (ae9e5ac8) and the [REC05 challenge](recovery05/PROTOCOL.md) (0c85026d) each used 32 fresh histories of TD candidate growth at q=.50 and a=b=.25, two roots, five arms and three snapshots per root. Each produced 960 observations and zero failures. Both are exploratory. REC05 follows the REC04 result. Keep the samples separate.

At g3 we preserved degrees and slot tags while exchanging endpoints. Short insertions spanned 2–4 original hops and long ones at least 10. REC04 changed 22 slots but allowed different deletions. REC05 changed the **same 20 slots** in five blocks, keeping first endpoints and the multiset of second endpoints fixed. Both arms remained connected. Median distances were 3 versus 15 in REC04 and 3 versus 14 in REC05. Passive arms replayed untreated future births on the altered graphs to separate inherited connectivity from the subsequent response of growth.

![Paired spectral gap comparisons](recovery05/comparison.png)

| g5 gap ratio | REC04 estimate [99% interval] | REC05 estimate [99% interval] |
|---|---|---|
| Long / short | 3.835 [3.298, 4.429] | 3.048 [2.624, 3.608] |
| Long / untreated | 3.638 [3.182, 4.137] | 2.916 [2.529, 3.423] |
| Short / untreated | 0.949 [0.861, 1.031] | 0.957 [0.877, 1.029] |
| Long / passive long | 1.001 [0.995, 1.006] | 0.998 [0.988, 1.007] |
| Short / passive short | 1.003 [0.999, 1.008] | 0.999 [0.995, 1.004] |

Average paired log ratios over roots within history, then over histories and exponentiate. Each family uses 20,000 history bootstrap draws and Bonferroni intervals targeting 95% simultaneous coverage. Under sign symmetry the first two comparisons in each study reach the two-sided Monte Carlo floor of 1/100001, Holm p ≈ .000050 across five tests. Both comparisons were positive in all 32 root-averaged histories per study. See [REC04 estimates and tests](recovery04/analysis.json) and [REC05 estimates and tests](recovery05/analysis.json).

Passive long/short ratios of 3.843 and 3.053 at g5 reproduce most of the contrast. Inherited connectivity suffices to produce a large effect here. Short rewiring alone and additional growth feedback remain unresolved. Intervals spanning one do not establish equivalence. Matching rules out different deletions as a necessary cause. Partner choice also changes cycles and bottlenecks. The gap sets the slowest decay rate for unit-rate normalized diffusion. It does not determine a physical speed, quantum dynamics or asymptotic scaling.

## Independent checks and replay

[REC04 review](review04/REVIEW.md) checked 960 gaps. [REC05 review](review05/REVIEW.md) reconstructed all 960 graphs and independently solved 320 g5 gaps. Maximum relative discrepancies were below 1e-11. Replays matched stored artifacts. Reviews reuse histories and add no statistical units. From this directory in a clean checkout of this checkpoint run

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum --quiet -c SHORTCUTS.sha256
python recovery04/replay.py && python recovery05/replay.py
```

## Parallel work and decision gates

* [Pilot audit](campaign-audit.json) checked 4,513/17,680 with zero errors. [E1 depth](e1-depth-audit.json) covers 447/752. [MG4 extension](../mg-rel-04/depth-historical-audit.json) covers 1,057/1,660 including 635 spectra and 422 mode records with 844 verified ranks. Including 324 focused tasks gives 1,381/1,984. The two queues are separate.
* The [earlier partial E1 review](e1-growth-readout/e1-partial-3146.json) at 3,146 pilot tasks covered 443 E1 tasks. An incorrect data root initially flagged all 443 as corrupt. Rerunning [pilot_review.py](pilot_review.py) with `--data-root "$PWD/data" --release-manifest "$PWD/PILOT-RELEASE.json" --output /tmp/e1.json` resolved the path error. Six branch/root combinations had 4/8 passes and two had 3/8, with all remaining decisions pending. Conservative lower bounds .193 and .111 fall below 2/3. The same eight histories yielded g7 perturbed F64 shuffle minus candidate .12497 [.12105,.12890] and .13230 [.12462,.13998], Holm p=.0078125 each. No independent confirmation or G1 promotion.
* [Engine 09](engine09/README.md) tested isolated interruption and recovery on two g5 scratch jobs. Production adoption still requires reviewed task binding, durable attempts and publication fault tests.

## Next discriminating test

Before measuring gaps, check whether a common set of slots can support short, intermediate (5–9) and long insertions. Record infeasibility and benchmark g6. Freeze a new seed pool, matching rule, interval family and g6 prediction before testing a graded response against a threshold. Measure changes in bottlenecks and cycles alongside distance. Keep passive replay. Continue [scheduled windows](WINDOWS-839.md) independently and leave holdouts sealed.
