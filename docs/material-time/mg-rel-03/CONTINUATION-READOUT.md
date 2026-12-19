# MG-REL-03 spectral continuation checkpoint

## 2026-12-19, 15:29 UTC — 30-minute checkpoint

The continuation advances A4 from 84 to 123 of 144 diagnostic tasks, including 39 of the original 60 unfinished g7 tasks. All 72 g6 cells and 51 of 72 g7 cells have complete results. All 73 recorded spectra, 125 nested stages and 50 complete-projector records passed the independent stored-diagnostic audit (100 confirmed rank completions). The 17 new exact-prefix spectra have the accepted implementation hashes. The 21 unfinished g7 tasks remain mandatory, from histories 105 and 106; no new successor measurements have been started.

Each branch (p=.75 lineage and its exact matched-composition shuffle) has four completely passing g6/g7 histories, and two unavailable histories pending completion. This reaches the numerical four-of-six decision threshold in both branches, with the final complete-coverage adjudication still pending. The separate matched F64 result from the prior session remains as reported. The previous checkpoint is preserved at `a2393ed1f50167724ecc8c143da185919e3247d5`.

The [independent audit](a4-review-results.json), [current per-history gate](depth-extension-results.json), [continuation session](continuation-session.json) and [artifact hashes](continuation-manifest.json) pin the checkpoint. Computation stopped at a verified boundary with all active children completed. Reproduce the review with `python a4_review.py`, `python analyze_depth.py` and `python continuation_checkpoint.py` under single-thread BLAS. Resume only missing tasks with `python depth_prefix_resume.py --workers 3 --budget 1500`, retaining the same scientific criteria, 3 GiB worker cap, single-thread FP64 and the [validated numerical continuation](NUMERICAL-CONTINUATION.md).

The prepared [MG-REL-04 protocol](../mg-rel-04/PROTOCOL.md) and [flow](../mg-rel-04/FLOW.md) define the endogenous tag-copy and symmetric innovation rule without a supplied D/T proportion. The first experiment begins only after the remaining A4 cells are reviewed. Three small algebraic tests pass and all source manifest hashes verify; no successor geometry or depth measurement is included in this checkpoint.

## 2026-12-19, 15:41 UTC — complete A4

**All 144/144 tasks complete.** The 60 outstanding g7 diagnostics (35 spectra and 25 complete-projector jobs) have results, with no pending, blocked or unverified cells. The independent stored-diagnostic audit checks all 84 spectra (143 nested stages), all 60 projector records (120 ranks), source hashes, degree-matched random snapshots and 28 exact-prefix spectra. The first seven newly completed spectra used the original solver. The final continuation scheduler completed all 21 post-checkpoint tasks with exit status 0. See the [complete diagnostic audit](a4-review-results.json) and [full per-history adjudication](depth-extension-results.json).

| Branch | G6/g7 full A4 passes | g7 baseline plateau range (octaves) | g7 after-10% plateau range |
| --- | ---: | ---: | ---: |
| p=.75, q=.75 lineage | 6/6 | 6.125–13.25 | 6.375–13.25 |
| exact-composition shuffle | 6/6 | 7.125–13.25 | 7.25–13.25 |

All g7 degree-matched random control plateaux are 1.0 octave and all pure-T controls 11.25 octaves. The full gate includes complete projected ranks, relative plateau and dimension stability, T trap-share and trap-fraction distinctions, and the earlier cheap screen. In lineage history 104, the g7 plateau is shorter than its shuffle counterpart, illustrating variation within the successful criterion. This establishes finite-window stability at the tested mixture and the joint matched F64 outcome, without establishing an interior phase region. Both branches pass, so local ordering is demonstrably beneficial for some observables but not necessary for this gate at the prescribed nominal composition.

The matched F64 benefit at g7 after perturbation remains +.119527 with 95% paired whole-history bootstrap interval [.111606,.126899], all six above .10. Complete rank-16 low-mode diagnostics now confirm a positive mean paired participation ratio difference and reduced trap share for lineage in both states and both sizes. All intervals below use 10,000 paired whole-history resamples of the six histories.

| Generation and state | PR(lineage)−PR(shuffle), mean [95% CI] | Trap share(shuffle)−trap share(lineage), mean [95% CI] |
| --- | --- | --- |
| g6 baseline | .062685 [.031763,.099450] | .112328 [.097417,.127192] |
| g6 after 10% | .066423 [.032497,.108278] | .102789 [.089336,.114988] |
| g7 baseline | .048829 [.012840,.082969] | .126308 [.117028,.135989] |
| g7 after 10% | .047282 [.011840,.080554] | .117467 [.109262,.126024] |

Thus the full G1 and +.10 matched F64 prerequisites are met in the scoped A4 experiment. The broader half-graph trap-cut result remains uncertain and the original grid's interior qualification remains unverified. Long-distance physical propagation, criticality and Lorentz diagnostics are outside this result. The external nominal p remains an input to the growth rule. The mathematical drift and finite-size root dependence of MG4-NEIGHBOR are now the next discriminator.

The [new frozen protocol](../mg-rel-04/PROTOCOL.md) was prepared before any successor calculations and is released for cheap breadth after this complete review. Keep both roots, all frozen parameter pairs, all control branches and the unconditional g7 extension; full G1 depth remains separately conditional on cheap qualification. Operational checkpoint `285e94940a8e7b4acc26a1a4dcd9c2765df797d7` was merged in [PR 42](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/42), and the previous 84-cell checkpoint remains accessible through the original Git revision. The source manifest of the frozen successor continues to point to the historical first-session readout.
