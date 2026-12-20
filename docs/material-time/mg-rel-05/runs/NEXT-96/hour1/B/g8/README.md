# Passive memory at g8

All six conditional contrasts passed the frozen 5% precision requirement at 1,679,616 edges. The pooled long-minus-short difference in unavoidable bridges reached −15.652 while the difference in bridge fractions fell to about −0.0000363. A small fraction of edges can still control paths between large regions.

The [release](../../Q/Q2-g8/memory-release.json) and [input manifest](INPUTS.sha256) were committed at `9dfe3ad0` before the first inference stream. The [decision rule](PROTOCOL.md) was applied once at 80 complete repetitions. The [time-only amendment](../g8-extension/README.md) was never used. The [original run](resources.json) took 1,355.14 seconds, with peak Linux process RSS of 209,756 KiB.

| Initial tag | Contrast | Expected | Observed | Simultaneous conditional interval |
|---|---|---:|---:|---:|
| T | ΔB/M × 10⁶ | −49.881 | −49.592 | [−50.381, −48.803] |
| D | ΔB/M × 10⁶ | −22.927 | −22.967 | [−23.552, −22.381] |
| Pooled | ΔB/M × 10⁶ | −36.404 | −36.279 | [−36.747, −35.811] |
| T | ΔU | −22.3294 | −22.2042 | [−22.5275, −21.8809] |
| D | ΔU | −9.0590 | −9.0996 | [−9.3711, −8.8282] |
| Pooled | ΔU | −15.6942 | −15.6519 | [−15.8488, −15.4550] |

The largest point error was 0.579% relative to the forecast. The most distant Student endpoint was 3.445% away. The smallest raw two-sided p was 0.2977 and the smallest Holm-adjusted value was 1. The six [intervals](statistics.json) use a single Bonferroni family. Precision is established here by containment, separately from tests of exact equality. The worksheet includes both the whole-repeat bootstrap check and the original-history bootstrap.

The conditional confidence intervals describe Monte Carlo error over continuations of the same 32 paired g3 histories. Across resamples of the original histories the forecast interval for pooled ΔU was [−18.1743, −13.5163]. These two sources of variation answer different questions. This validation adds no independent g3 histories. Its evidence is restricted to passive shared births and slots. None of these forecasts concern the eigengap, a common clock, or the existence of universal scaling.

[All 5,120 rows](continuations.csv) and [receipt](receipt.json) are retained. The [compressed solver](../B3/tree.cpp) and [independent direct sparse reconstruction](direct.cpp) agreed on absolute bridge count and weighted product sum in all 16 selected g8 graphs. The scalar scoring tests independently recompute integer totals, intervals and Holm values. Both passed.

From B with one BLAS thread and the 3 GiB VM cap, verify the approved inputs and repeat the score with

```bash
(cd g8 && sha256sum -c INPUTS.sha256)
python g8/run.py
python -m pytest -q g8/test_score.py
```

A complete table causes validation and re-scoring only. The original generation command was also `python g8/run.py`. The [protocol](PROTOCOL.md) specifies how it checkpoints and resumes any incomplete original computation. There is no outstanding repeat.
