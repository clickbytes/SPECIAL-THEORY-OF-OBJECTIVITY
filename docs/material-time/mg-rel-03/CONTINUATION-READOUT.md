# MG-REL-03 spectral continuation checkpoint

## 2026-12-19, 15:29 UTC — 30-minute checkpoint

The continuation advances A4 from 84 to 123 of 144 diagnostic tasks, including 39 of the original 60 unfinished g7 tasks. All 72 g6 cells and 51 of 72 g7 cells have complete results. All 73 recorded spectra, 125 nested stages and 50 complete-projector records passed the independent stored-diagnostic audit (100 confirmed rank completions). The 17 new exact-prefix spectra have the accepted implementation hashes. The 21 unfinished g7 tasks remain mandatory, from histories 105 and 106; no new successor measurements have been started.

Each branch (p=.75 lineage and its exact matched-composition shuffle) has four completely passing g6/g7 histories, and two unavailable histories pending completion. This reaches the numerical four-of-six decision threshold in both branches, with the final complete-coverage adjudication still pending. The separate matched F64 result from the prior session remains as reported. The previous checkpoint is preserved at `a2393ed1f50167724ecc8c143da185919e3247d5`.

The [independent audit](a4-review-results.json), [current per-history gate](depth-extension-results.json), [continuation session](continuation-session.json) and [artifact hashes](continuation-manifest.json) pin the checkpoint. Computation stopped at a verified boundary with all active children completed. Reproduce the review with `python a4_review.py`, `python analyze_depth.py` and `python continuation_checkpoint.py` under single-thread BLAS. Resume only missing tasks with `python depth_prefix_resume.py --workers 3 --budget 1500`, retaining the same scientific criteria, 3 GiB worker cap, single-thread FP64 and the [validated numerical continuation](NUMERICAL-CONTINUATION.md).

The prepared [MG-REL-04 protocol](../mg-rel-04/PROTOCOL.md) and [flow](../mg-rel-04/FLOW.md) define the endogenous tag-copy and symmetric innovation rule without a supplied D/T proportion. The first experiment begins only after the remaining A4 cells are reviewed. Three small algebraic tests pass and all source manifest hashes verify; no successor geometry or depth measurement is included in this checkpoint.
