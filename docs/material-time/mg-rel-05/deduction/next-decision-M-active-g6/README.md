# The targeted direct source persists to g6, mainly through earlier memory

**Evidence status: fresh exploratory direction supported at g6.** All 32 attempted independent histories passed both-root targeted selection and both-kernel continuation (exact pointwise 95% feasibility [0.89112,1]). The same matched intervention was reused, with new independent seeds, one trajectory from g3 to g6 per arm and kernel, and nested g4/g5 prefix measurements. No prior history or main validation family was opened. [Frozen protocol](PROTOCOL.md) at commit `2c2ec46cc84a6a005533b2f127afb731b28f199c`.

The high/low arms share the twenty deleted oriented slots, every vertex degree, initial tags and composition, and per-block (slot tag, inserted length on untreated graph, inserted edge line degree) multisets. They can differ in other neighborhood and cut observables. The primary candidate direct topology component is the exact weighted 0.375Δδ term of the conditional T-birth source. It excludes the separate composition term. This is an algebraic decomposition on paired evolving states and does not establish causal mediation.

## Registered g6 direction

All quantities are high minus low, with both roots averaged per history. Two-cell Bonferroni Student intervals span a family error 5%.

| g6 quantity | Mean direct source | Simultaneous 95% interval | Decision |
|---|---:|---:|---|
| B/M | +0.0000118520 | [0.0000100457,0.0000136583] | Positive |
| U | +0.00785221 | [0.00726948,0.00843495] | Positive |

These are positive integrated contributions. They can persist even after the underlying conditional source declines because the exact bridge recurrences transport past source contributions.

## Finite scaling and the role of early contributions

| Quantity | g4 direct mean | g5 direct mean | g6 direct mean | g6/g5 ratio | Finite exponent log(ratio)/log 6 |
|---|---:|---:|---:|---:|---:|
| B/M | 0.000146459 | 0.0000483046 | 0.0000118520 | 0.24536 [0.22513,0.26437] | −0.78416 [−0.83220,−0.74251] |
| U | 0.00346599 | 0.00544152 | 0.00785221 | 1.44302 [1.43934,1.44663] | +0.20468 [0.20325,0.20608] |

These pointwise bootstrap finite exponents are near the passive bridge-memory powers −4/5 and +1/5. They are exponents of transported conditional source components between these two nested sizes, not independently established active asymptotic scaling exponents.

Separate the direct source by the size range in which it was generated, using the same final g6 transport weights:

| Origin of g6 direct contribution | B/M | U |
|---|---:|---:|
| g3→g4 | 8.33303e−6 | 0.00735245 |
| g4→g5 | 3.18786e−6 | 0.000486251 |
| g5→g6 | 3.31109e−7 [−6.42309e−7,1.26813e−6] | 1.35119e−5 [−5.35328e−6,3.15722e−5] |

The contributions from g3–g5 account for about 97.2% of the mean B/M component and 99.8% of the U component at g6. The new g5–g6 contribution alone is unresolved for both quantities. This is the key interpretation: the direction of the integrated source persists mainly because the bridge-memory equations propagate an earlier effect. Continuing positive local forcing through the latest range is not established.

The candidate motif disagreement rates were 1.823%, 2.081%, and 1.984% at g4, g5 and g6; balanced rates 1.837%, 2.079%, 2.009%. These describe the tested finite range and provide no asymptotic conclusion about the [coupling theorem's](../next-decision-M-active-bound/README.md) sublinear-mismatch premise.

## Other source and geometry outputs

At g6 the descriptive candidate-minus-balanced integrated total source difference was +0.000194957 for B/M (pointwise 95% [0.0000245374,0.000415739]) and +0.0225214 for U ([0.0122549,0.0366236]). No new equivalence margin or boundary claim was registered at g6. Candidate observed B/M contrast +0.000323511 [−0.0000877433,0.000779642] and U −0.115748 [−0.467990,0.201753] remain uncertain. Source evidence and observed bridge geometry are separate.

[Complete readout](summary.json) retains composition and total sources, passive and forced means, observed endpoints, residuals, source-component intervals and mismatch rates. All secondary intervals use 20,000 common whole-history resamples.

## Verification and reproduction

[Per-history atomic receipts and integer telemetry](history). Each of the 32 histories binds a hash of the raw telemetry and frozen scope. Independent audit verified all 64 root selections, 384 endpoint rows and 1,188,864 paired kernel events, including endpoint source weights, registered primary intervals and mean ratios. Native candidate and direct bridge martingale checks ran through g4 on history 1. [Audit log](audit.log). Original run completed in approximately 278 seconds with one BLAS thread, 3 GiB VM cap and nice 10. Near completion sampled Linux VmPeak 200,808 KiB, VmHWM 149,600 KiB, one thread.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c FREEZE.sha256
nice -n 10 python audit.py
sha256sum -c EVIDENCE.sha256
```

Off-ledger replay is available via `nice -n 10 python audit.py --replay`. The unresolved late source and transport-dominated scaling motivate a new experiment measuring event-window-local forcing at larger sizes with prospective power, alongside independent geometry observables. The earlier g5 boundary challenge remains a separate tested result.
