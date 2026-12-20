# NEXT-96 · Independent test of ordered changes in the gap

Longer insertions increased the geometric mean gap at g5 and g6 under passive matched growth. Individual histories reversed this order. The result is conditional on the frozen graph selection rule and does not establish universal geometry.

## Registered decision

**SUPPORTED_IN_TESTED_RANGE** for the four conditional mean log-gap contrasts. The [frozen protocol](PROTOCOL.md) at d562defe specified at least 120 eligible complete pairs. All 128 of 128 fresh histories passed for both roots, with an exact two-sided 95% feasibility interval of [0.97159, 1]. There were no replacements, exclusions, failed measurements or fallback solves. The two roots are averaged on the log scale within each history. The 3,072 graph measurements therefore supply 128 independent blocks. The separate blind namespace remains unopened.

S, M and F denote 2–4, 5–9 and ≥10 untreated graph hops. Each entry below is a geometric mean ratio. The registered confidence intervals are Bonferroni-adjusted t intervals over four contrasts, with family coverage targeted at 95%. The bootstrap column uses simultaneous max-standardized intervals from the same 20,000 history draws across all four endpoints.

| Size | Contrast | Ratio [joint t interval] | Joint bootstrap | Raw p | Holm p | Positive / 128 |
|---|---|---:|---:|---:|---:|---:|
| g5 | M/S | 1.2190 [1.1700, 1.2702] | [1.1740, 1.2658] | 3.63×10⁻²³ | 1.09×10⁻²² | 113 |
| g5 | F/M | 1.3070 [1.2389, 1.3789] | [1.2446, 1.3726] | 2.69×10⁻²⁴ | 1.08×10⁻²³ | 109 |
| g6 | M/S | 1.2194 [1.1666, 1.2745] | [1.1708, 1.2699] | 4.36×10⁻²¹ | 4.36×10⁻²¹ | 113 |
| g6 | F/M | 1.3074 [1.2339, 1.3853] | [1.2401, 1.3784] | 5.26×10⁻²² | 1.05×10⁻²¹ | 109 |

All four lower endpoints also exceed the separate 1.10 practical target. No observations are missing, so best and worst sign counts coincide. [Full analysis](analysis.json) includes marginal bootstrap intervals, root-specific means, sign bounds and changes in U and Z. The t calculation relies on independent history draws and a mean approximation. The planned power depended on pilot dispersion carrying across sizes. The bootstrap check resamples histories from this sample.

## Held-size numerical forecast

Before replication, the pilot predicted g6 M/S 1.1940 and F/M 1.3647. The observed deviations were +2.12% and −4.20%. Both are within the 10% engineering tolerance. The graded model's mean squared log error was 0.001140, below the constant model's 0.055596 and both single-step errors (0.077950 for an early step and 0.043904 for a late step). Observed g6 F/S was 1.59423 against 1.62943 predicted. For a single exponential mode the relaxation time is reciprocal to the gap, giving about 37.3% shorter geometric mean relaxation time in F than S. This comparison is with the short arm. It gives no absolute physical time and concerns only the slowest nonconstant mode.

## Boundaries and adverse examples

At each size 95/128 paired histories had both adjacent ratios above one. The paired F/S ratio fell below one in four histories at g5 and five at g6. At g6 h118 gave the lowest paired F/S (0.7621). For individual T roots h53 gave just 0.3915. The lowest paired M/S was 0.6832 at h107 and the lowest paired F/M was 0.7384 at h26. [Directions](directions.csv) shows all histories. These examples were selected retrospectively. They rule out a deterministic statement that each longer intervention improves relaxation.

The bands change endpoint pairing and cycles. Matching initial Z within the registered tolerance neither fixes all cuts nor guarantees equal Z after growth. For example, at g6 the average F−M change in U was +0.02198 despite the positive gap contrast. A mechanism involving changes within multiply connected regions remains possible. This study does not identify a causal mediator. It does not test different grammars, asymptotic exponents, quantum propagation or physical scales.

## Evidence and checks

[Receipt](receipt.json) lists all 128 checksummed [history records](history/). One worker took 764.7 seconds including final analysis. Peak RSS was 238,564 KiB. Maximum primary normalized eigenpair residual was 4.46×10⁻¹⁴ or smaller. Resuming the completed job reproduced all reported results without rerunning growth. [Replay instructions](OPERATIONS.md) describe the compressed representation by ancestry and deterministic streams.

The [independent audit](verification.json) rechecked the statistics and support rules across all histories. A fixed subset of five histories reproduced all 120 graph, tag and birth hashes by native growth. Its 40 g6 bridge-volume calculations agreed exactly, and the maximum relative gap discrepancy under independent block inverse iteration was 1.22×10⁻¹⁰ or smaller. The [additional adverse-case replay](exception_checks.json) covers the four histories selected after examining the directions. Run these supplementary checks from MG5 under the protocol environment.

~~~bash
dir=runs/NEXT-96/hour1/A/A4r2
python "$dir/exceptions.py"
python "$dir/check_exceptions.py"
~~~

[Decision and checkpoint tests](test_replication.py) cover the support boundary, technical hold, cycle and path volumes, clean resume and corrupt-record quarantine in a temporary directory. Run `python runs/NEXT-96/hour1/A/A4r2/test_replication.py` from MG5.
