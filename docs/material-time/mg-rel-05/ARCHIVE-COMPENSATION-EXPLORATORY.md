# Archived compensation and scarcity contrasts (exploratory)

This reanalysis pairs candidate with exact shuffle, balanced, and identity within q/epsilon, root, history, and generation, using the 204 archived replay records. It does not read pilot, confirmation, or blind data.

The candidate-minus-shuffle cancellation-ratio contrast is positive in 39 strata, negative in 1, and zero/missing in 0 of 40 q/epsilon × root × generation strata. Because cancellation ratio is abs(P-Q)/(P+Q), positive means greater imbalance and weaker relative cancellation in candidate than exact shuffle; negative means stronger relative cancellation in candidate. Candidate normalized absolute mass is lower than shuffle in all 40 strata. Thus the between-arm pattern is lower gross interface mass together with greater residual imbalance in candidate, not increased candidate cancellation. The pooled decline in cancellation ratio across generation reported elsewhere is a within-archive size trend and is distinct from this between-arm comparison.

The table averages stratum means equally across the 40 q/epsilon × root × generation strata; those are descriptive summaries, not pooled history-level estimands. Each contrast is candidate minus comparator.

| Comparator | Metric | Mean of 40 stratum means | Strata positive / negative / zero | Descriptive CIs excluding zero (positive / negative) |
| --- | --- | ---: | ---: | ---: |
| shuffle | normalized_absolute_mass | -0.0047540045 | 0 / 40 / 0 | 0 / 38 |
| shuffle | cancellation_ratio | 0.23968605 | 39 / 1 / 0 | 26 / 0 |
| shuffle | absolute_delta | -3.0228884e-05 | 27 / 13 / 0 | 8 / 2 |
| shuffle | boundary_over_M | 2.2058613e-05 | 25 / 10 / 5 | 4 / 0 |
| balanced | normalized_absolute_mass | 9.3188463e-06 | 24 / 1 / 15 | 13 / 0 |
| balanced | cancellation_ratio | -0.0022455078 | 10 / 15 / 15 | 2 / 4 |
| balanced | absolute_delta | -1.1811976e-05 | 12 / 12 / 16 | 2 / 4 |
| balanced | boundary_over_M | -2.2326532e-08 | 1 / 2 / 37 | 0 / 0 |
| identity | normalized_absolute_mass | 0.00012643639 | 34 / 3 / 3 | 27 / 0 |
| identity | cancellation_ratio | -0.020936042 | 15 / 23 / 2 | 2 / 5 |
| identity | absolute_delta | 2.3112922e-05 | 25 / 13 / 2 | 4 / 2 |
| identity | boundary_over_M | 1.7723545e-05 | 17 / 4 / 19 | 1 / 0 |

For each comparator and metric, the CSV retains all six paired history differences, including undefined cancellation pairs as null. The JSON reports mean paired contrasts and 10,000 whole-history bootstrap marginal percentile intervals, resampling history IDs jointly across both roots for each q/epsilon. With six histories these intervals are descriptive only, not simultaneous or confirmatory.

Normalized absolute mass and boundary/M quantify interface mass and signed boundary contribution. Cancellation ratio summarizes imbalance conditional on nonzero P+Q; lower values mean stronger relative cancellation. The contrasts do not identify a causal mechanism or establish graph-driven selection. This report does not estimate within-branch size trends.

Source replay audit SHA-256: `e027d2fb4cf9ca550274bf409e69ce266475a0a5124b56859518251ad09289b6`. MG4 artifact manifest SHA-256: `51779f123f9ffb015e9769ad4f303a6e2d63a99c47dd8b0205a8ed93b799b4b9`. Replay-analysis JSON SHA-256: `adaec35095949283edb83369c4fd97ae7b54f503e8ec7afc621b611bd5e3f54f`.

See `archive-compensation-summary.json` for source hashes and all strata; `archive-compensation-contrasts.csv` for paired raw values and differences.
