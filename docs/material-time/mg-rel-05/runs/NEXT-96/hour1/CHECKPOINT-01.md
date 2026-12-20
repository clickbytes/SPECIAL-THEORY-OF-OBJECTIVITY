# NEXT-96 execution · checkpoint 1

20 December 2026, 20:19 CET. The initial workflow is preserved in [flow-next](../../../flow-next/README.md). The following results were obtained in the first eleven minutes of the coordinated session. All experiments outside the original frozen MG5 pilot use separate paths and releases.

## Accepted results

* [Geometry](A/A2/README.md): all six h12 D reversals were reproduced by exact rational inertia with reversed labels. On the g5 passive pair, the share of slow-mode energy on bridges falls from 6.82% to 2.30%, yet the gap decreases by 11.55%. The greatest slow-mode gradient occurs on an unchanged edge with a 64-hop bypass. This supports investigating cyclic bottlenecks alongside bridges. The blockwise gap identity describes interacting topology changes, without assigning causal effects to individual blocks.
* [Feasibility](A/A3/README.md): the original twenty REC05 slots cannot support the proposed middle band on 52 of 64 roots. Only two complete histories support all three bands. [Q1 is held](Q/Q1/held.json). An archive-only joint selection redesign found all three bands on 64 of 64 roots. The observed relative weighted-cut span is at most 5% in 63 roots and at most 10% in all 64. Support for variation within each band remains incomplete. No spectral outcome selected the redesigned comparisons.
* [Memory](B/README.md): the sealed 128-repeat continuation test supports the conditional predictions for all twelve cells at the predeclared 5% numerical resolution. The expected long-minus-short U difference is −7.66484 at g6 and −10.96762 at g7. The measured means are −7.64471 [−7.71678, −7.57264] and −10.93085 [−11.03874, −10.82296], simultaneous Student intervals. Maximum relative endpoint error across all targets is 2.472%. The implementation compresses exact bridge-cut products and passes 32 independent full graph checks. There are still 32 original paired histories.
* [Clock calibration](C/C4/calibration.json): all fixture tests passed, including incompatible factors. The [archived transfer test](C/archived/README.md) shows that the heat-trained factor 1.025 at g3 gives a held-back wave NRMSE of .23464 [.20512,.27106], worse than unity by .12244 [.08752,.16016]. At g5 the heat factor is unity and the three short-return losses stay below .10. Slow heat and wave factors differ as required by their operators. The archived scoring group contains 16 paired histories. A universal shared time factor remains unsupported.
* [Local return agreement](Q/return-locality/README.md): a closed path from a vertex at common-edge distance r from the changed endpoints cannot traverse an edited edge in at most 2r steps. All diagonal adjacency and Laplacian polynomials of that degree agree. At g5, 94.93% of all vertices and 58.51% of the original cohort have guaranteed equal lazy returns through eight steps. This is compatible with a changed global relaxation mode.

## Frozen production queues

[PR 98](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/98) archives 6,472 computed MG5 tasks and 1,561 MG4 depth tasks. The [E1 checkpoint readout](Q/queue-readout/e1-6472.json) checks the exact committed state at 669a9d48. All eight branch/root arms pass six histories with two pending. The conservative one-sided lower bound is .40031 and remains below 2/3. Power sizing remains unavailable until complete. The [readout script](Q/queue-readout/e1_checkpoint.py) uses committed state files while reading only the corresponding immutable validated output artifacts. Both production supervisors continue under the existing release.

All numerical claims above concern graph units and defined probes. The registered cross-grammar universality test and physical calibration remain open. Subsequent experiments will require their own frozen designs.

## Reproduction and verification

Follow each linked report. The compressed continuation and archived probe suites passed 13 tests together. Agent inputs, commands and checks are recorded in sibling receipts. Source hashes are checked before accepting new tasks.
