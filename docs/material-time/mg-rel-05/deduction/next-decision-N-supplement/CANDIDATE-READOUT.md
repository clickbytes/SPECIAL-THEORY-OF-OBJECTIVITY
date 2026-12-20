# Eight completed fixed-graph E7 supplemental pilot tasks

20 December 2026. **All eight separately versioned candidate tasks are
COMPUTED, audited, and archived.** The original frozen release and
native states remain unchanged. The coordinator authorized execution
of this narrow family50 development supplement only, after the
[admission ledger](ADMISSION.md) and native large
[benchmark](BENCHMARK.md) passed. No family51/52, blind grammar,
growing-event dynamics or new statistical history.

[Readout design](CANDIDATE-READOUT-PROTOCOL.md) was committed at
`63a27b1881` before reading the paired observations. The
[raw archive](candidate-run-evidence/archive), [command receipts](candidate-run-evidence),
and [full paired data](candidate-run-evidence/readout) preserve the
original plan, source/code references, state/result checksums, attempt
logs, every output, and every comparison. The supplemental manifest
SHA256 is unchanged from the candidate admission:
`571cca73f8d1e24d64a06bb01329c704bd44493a8a68cd1cf0deb770947ff679`.

| Command | Actions | Verified outcomes |
|---|---:|---|
| run | 8 | 8 COMPUTED |
| audit | — | 8 COMPUTED |
| resume | 0 | 8 COMPUTED |
| report | — | 8 COMPUTED |

All input provenance was reverified at calculation, before committing
each result and during the final audits. Full native growth archive
state digests agree with the admission and benchmark. Each base/10
pair uses identical seeded uniform, central and peripheral source IDs
chosen on the verified baseline graph. The one-thread serial solver
workload totaled 155.434 s, maximum process RSS 259,120 KiB. Native
input verification, plan/readout and other command overheads are
outside this timed solver workload. The seeded sources differ from
the frozen engineering benchmark and the serial process uses a
cumulative high-water RSS; no matched throughput claim is made from
these new timings.

## Corrected observations

The [120 heat mass receipts](candidate-run-evidence/readout/summary.json)
pass the probability normalization tolerance, with maximum relative
conserved mass discrepancy 6.66e-16 and zero clipped negative mass.
Across both graph tags, 288 positive-time graph/source/quantile
observations compare probability mass radius to frozen squared-field
radius. The probability radius was larger in 192 cases and equal in
96, never smaller in this sample. The maximum difference was two
graph hops. This independently extends the earlier small path/star
semantic counterexample to native g6/g7 development snapshots.

Within the four paired root-size contexts (one history), compare the
disturbance minus base at the same source, time and quantile:

| Paired metric | Rows at positive times | Negative | Same | Positive |
|---|---:|---:|---:|---:|
| Heat probability radius | 144 | 2 | 141 | 1 |
| Heat squared-field radius | 144 | 2 | 139 | 3 |
| Centered wave energy radius | 864 | 2 | 862 | 0 |

All nonzero paired radius changes were one hop. The three
probability-radius changes occurred in peripheral (two) and uniform
(one) sources; none of 48 central-source quantile contrasts changed.
Continuous probability-tail summaries show small differences even
when a quantile stays in the same integer bin. Maximum absolute
probability-tail fraction difference is approximately .00194.
The [heat quantiles](candidate-run-evidence/readout/paired-heat.csv)
and [complete tail rows](candidate-run-evidence/readout/paired-heat-tail.csv)
retain all contrasts, including zeros.

Sampled threshold detection counts were more sensitive in these
cases. The final count differed in 27/36 heat-probability threshold
contrasts (max nine vertices), 26/36 heat-amplitude contrasts and
87/216 wave-amplitude contrasts (max seven vertices). In the central
cohort, 11/12 heat-probability arrival contrasts changed despite no
change in its probability quantile radii. These are first sampled
detections at discrete times and preserved right-censor counts.
They do not certify continuous-time arrival or causality. All
[arrival rows](candidate-run-evidence/readout/arrivals.csv) and
the full interval histograms in the raw results remain available.

For the centered wave-energy calculation, maximal relative error
decreased after halving dt, reproducing the earlier calibrated
second-order behavior:

| dt | Max centered relative error | Max legacy half-step error |
|---|---:|---:|
| 1/8 | .01072858 | .10325141 |
| 1/16 | .00268426 | .05145919 |

The centered-energy error reduces by approximately four times and
the legacy half-step error by approximately two. Despite that large
energy synchronization correction, centered and legacy energy-radius
quantiles agree in all 1,728 positive-time single-graph comparisons.
Both old and corrected fields are preserved separately. The
[wave rows](candidate-run-evidence/readout/paired-wave.csv) and
[energy diagnostics](candidate-run-evidence/readout/energy-diagnostics.csv)
include every kappa, integrator step, source and time.

The analysis remains confined to engineering validity and descriptive
mechanism diagnostics. These measurements share one native history,
so contrasts have no independent-history confidence interval.
Neither equality of coarse quantile bins nor variation of detection
counts establishes a common or different propagation exponent.
Independent grammar/history/schedule transfer, calibrated late-time
front measurements and event-level propagation are still required
for H7/U3. No new native solver or physical interpretation is admitted.

## Reproduction

From this directory:

```bash
bash replay-candidate-readout.sh
```

This verifies all archived evidence hashes, checks source and result
identity against the candidate ledger, recomputes every CSV and the
summary into a disposable output directory, and compares bytes. It
does not rerun or overwrite native or supplemental archived results.
A full calculation replay uses the prior admission procedure and a
new isolated workspace only after separate authorization and native
source verification.
