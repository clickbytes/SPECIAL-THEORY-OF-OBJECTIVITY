# L5 statistics and independent review checkpoint

Date: 2026-12-20. Status: result-blind implementation and synthetic calibration only. No pilot outcomes were read; no pilot, confirmatory, or blind jobs were launched. This is not a statistical release recommendation.

## Implementation and reproduction

`statistics.py` implements one-sided exact Clopper–Pearson lower success bounds; paired whole-history block bootstrap intervals with a maximum-|t| simultaneous critical value; Holm adjusted p-values; strict interval-containment equivalence; and sample-size/power simulation. Bootstrap rows are resampled intact across contrasts, so the matched roots, sizes, and arms represented in a row remain together. Rows containing any non-finite/censored contrast are explicitly counted and omitted only from complete-case continuous estimates. The result reports both complete and missing block counts; no imputation occurs. This does not replace the protocol's conservative missing-count denominator for binary success bounds.

Power sizing takes preregistered target effects and, preferably, whole paired pilot vectors. It resamples centered vectors to preserve empirical cross-contrast covariance, and uses a conservative Bonferroni two-sided threshold as an upper bound on Holm's per-test thresholds when assessing joint power. It targets 90% familywise/joint power at family alpha .05, returning the larger of the confirmatory size and minimum 32 for the separate blind size. Before pilot variance is available, the routine returns `UNKNOWN_NO_PILOT_VARIANCE`; no numeric campaign power is asserted. Inputs based only on supplied marginal SDs are permitted for synthetic calibration, but paired vectors are the protocol-aligned route.

Commands from repository root:

```bash
python -m py_compile docs/material-time/mg-rel-05/statistics.py
pytest -q docs/material-time/mg-rel-05/tests/test_statistics.py
```

Synthetic test result: **4 passed**. Calibration covered CP boundary cases and `CP(8,10)=0.4930986989367976`; a deliberately paired two-column synthetic sample retained a 2:1 relation in bootstrap estimates and interval endpoints; one row with a missing entry was reported as 1 missing / 4 complete; Holm `[.01,.04,.03]` returned `[.03,.06,.06]`; equivalence containment passed for `[-.09,.08]` within ±.10 and failed at a boundary of -.10; the unknown-power path retained 32 confirm +32 blind; synthetic SD and paired-vector interfaces returned a planned `n=49` and 0.908 simulated joint power under the artificial supplied inputs. That numeric toy result is not campaign power and is not based on MG-REL-05 outcomes.

SHA-256 at this checkpoint:

- `statistics.py`: `b0761ad0f8edba4b2bc6ea031d28f5f8b1db24c09321dbcaaeac262c53e3fb88`
- `tests/test_statistics.py`: `c705de5c20b61fe2bb4776ddab7535776c9411b01170de02c357dd6aa592d42a`
- This report hash: calculate after final edits with `sha256sum docs/material-time/mg-rel-05/L5-STATISTICS-REVIEW.md`.

## Direct literature review

Closest statistical methods and their scope:

- Clopper and Pearson, “The use of confidence or fiducial limits illustrated in the case of the binomial,” *Biometrika* 26(4), 404–413 (1934), [DOI 10.1093/biomet/26.4.404](https://doi.org/10.1093/biomet/26.4.404). This is the exact binomial inversion underlying the one-sided success lower bound here. Its model is independent Bernoulli trials; the MG-REL-05 implementation must define the required branch/root success indicator and include missing outcomes as failures in the relevant preregistered denominator.
- Holm, “A Simple Sequentially Rejective Multiple Test Procedure,” *Scandinavian Journal of Statistics* 6, 65–70 (1979), [publisher/index record](https://www.ime.usp.br/~abe/lista/pdf4R8xPVzCnX.pdf). Holm controls familywise type-I error under arbitrary dependence and is implemented for test p-values. Holm adjustment alone does not construct simultaneous confidence intervals; the separate max-statistic bootstrap handles the continuous contrast family.
- Hothorn, Bretz and Westfall, “Simultaneous Confidence Intervals Based on the Percentile Bootstrap Approach,” *Computational Statistics & Data Analysis* 52(4), 2158–2165 (2008), [DOI 10.1016/j.csda.2007.07.005](https://doi.org/10.1016/j.csda.2007.07.005). This is a relevant simultaneous-bootstrap reference, though its percentile construction differs from this module's paired whole-block max-|t| construction. The protocol's block resampling is essential because each history jointly supplies paired arms and checkpoints.
- The nearest substantive model analogues are Carro, Toral and San Miguel, “The noisy voter model on complex networks,” *Scientific Reports* 6, 24775 (2016), [DOI 10.1038/srep24775](https://doi.org/10.1038/srep24775), and Hambly and Kumagai, “Diffusion on the scaling limit of the critical percolation cluster in the diamond hierarchical lattice,” [publisher record](https://waseda.elsevierpure.com/en/publications/diffusion-on-the-scaling-limit-of-the-critical-percolation-cluste/). The former studies noisy copying on fixed complex networks and finite-size ordering; MG-REL-05 has asynchronous growing bounded-degree graphs with inherited edge labels and paired root/schedule/grammar contrasts. The latter studies diffusion on a recursive random fractal with a resistance metric; MG-REL-05 uses its endogenous graph metric and does not assume that limiting framework. Neither validates transfer to this process.

These are nearest known methods and model classes, not an exhaustive priority search. No novelty or universality claim is made from this review. A formal literature update and exact claim-to-source scope review remain required before any final H/U decisions.

## Unsupported and pending criteria

- No pilot variance vectors exist in this checkpoint; numeric power, final confirmatory allocation, and power adequacy are unknown. Minimum 32 confirmatory and 32 independent blind histories remain mandatory. No sample reduction is supported.
- The fixed family of primary estimands and corresponding p-values still needs to be instantiated against the released campaign evidence and audited for all predeclared roots, sizes, arms, grammars, and contrasts. The utilities do not themselves validate a task ledger or certify data provenance.
- Bootstrap interval coverage and familywise behavior have only synthetic structural checks, not a calibrated stochastic-coverage study over the actual estimator distributions. Missing/censored continuous rows are reported complete-case; sensitivity bounds and missingness diagnostics must accompany campaign inference.
- No independent counterexample, confirmation, blind validation, H1–H7 or U0–U4 decision, or scientific claim promotion is available.
- The L3/L4 estimator scope and outcome provenance remain governed by their own reports; this L5 checkpoint does not certify their scientific estimands.

## Proposed append-only finding

**MG5-L5-STAT-001 (2026-12-20, implementation-only):** A result-blind statistical utility module passed synthetic checks for exact one-sided binomial lower bounds, paired whole-history bootstrap structure with 10,000 resamples, simultaneous max-statistic intervals, Holm adjustment, strict equivalence containment, explicit missing-block counts, and a power-planning interface that preserves ≥32 confirmatory and ≥32 blind histories. Evidence status: implementation/control only, not a campaign measurement. Assumptions: independent history rows; paired columns within each history; pilot paired vectors, when later supplied, are representative for variance planning. Reproduction: commands above. Code/test hashes are listed above. Negative control: paired synthetic contrasts retain their deterministic ratio under row resampling; one deliberately incomplete row stays explicit. Limitations: no actual pilot variance, no campaign-level family construction or provenance audit, no bootstrap operating-characteristic calibration, and no numeric campaign power. Next unresolved question: after authorized pilot release, do frozen paired pilot vectors yield ≥90% joint familywise power at alpha .05 at a feasible sample size while preserving all required contrasts and missingness accounting?
