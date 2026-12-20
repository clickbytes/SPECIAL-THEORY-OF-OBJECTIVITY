# E4 shared-stream identity null across the complete grid

**MG5-E4-DEV-20261220-01. Result-blind synthetic calibration.** The 125-cell, four-size global identity moment rank test preserves the native cross-cell slot and branch coupling. In 512 independent n=8 synthetic validation groups, its nominal 5% rule rejects 18 groups (3.52%, exact pointwise MC95 2.10–5.50%). The known-model diagnostic is ready for a complete audited E4 identity input, with no E4 artifact yet opened.

The [prospective calibration protocol](PROTOCOL.md) was frozen at 66c9c5dbe8. It extends the existing [single-f identity test and exact urn moments](../next-decision-Q-urn/README.md), which do not by themselves calibrate a maximum across the shared-stream grid. Native family50 growth uses common parent slots, inheritance and innovation streams across q/epsilon cells and roots. Under symmetric identity the two root tag vectors are complements at every slot. Hence eight paired root histories provide eight independent D-root moment trajectories, not sixteen. Across grid cells the observations are dependent. Treating every cell as a separate sample or randomly permuting roots or q/epsilon coordinates would destroy the native coupling.

## Simulation

[The fixed grid](pairs.csv) covers all 125 released q/epsilon pairs. [The C++ simulator](joint_null.cpp) represents the 125 tags at each physical slot in two machine-word bitsets. Each shared parent draw replaces its tag vector with six identical birth vectors. A pair of shared uniform 53-bit draws supplies the binary64 inheritance/innovation threshold mask. Binary bit-plane counters update all 125 D-counts simultaneously. This is equivalent to maintaining a separate tag vector per condition but greatly reduces computation. Four disjoint fixture histories compare every parent, child and count against explicit unpacked tag vectors through g4 for all cells. At f=0, exact absorbing D-root counts are required at every reported size.

The moments are computed through order eight by the earlier finite identity recurrence using the exact discrete threshold flip probabilities. All 1,500 checked first, second and fourth moment values across 125 cells and four sizes agree with the prior ideal-percentage urn table to maximum absolute difference 3.89e−16. The [full eight-moment table](moments.csv) is retained. The slight binary64 threshold quantization is explicitly shared with the synthetic generator. No fresh native graph or family50 outcome is accessed.

For each of 2,048 reference and 512 independent validation groups, the fixed statistic is the maximum over nondegenerate cells, g3–g6 and moment powers 1,2,4 of the absolute departure divided by exact model SE for n=8. Deterministic cells are exact controls. [All 2,560 groups](groups.csv) retain their maximum, location and count-path fingerprint. The rank p-value uses the inclusive reference tail, with ties retained. The global maximum is calibrated under this specified joint identity model. It is not a generic bootstrap confidence interval or a test of the candidate or balanced variance law.

| Quantity | Value |
|---|---:|
| Synthetic trajectories (each shared across 125 cells) | 20,480 |
| Reference groups | 2,048 |
| Validation groups | 512 |
| Reference 50th percentile | 5.44653 |
| Reference 95th percentile | 10.59868 |
| Reference 99th percentile | 14.02168 |
| Validation rejections at .05 | 18 |
| Validation rejection fraction | .03516 |
| Exact pointwise MC95 | [.02097,.05499] |
| Injected all-D output at f=.5, g6 rank p | .000488 |

The calibration is consistent with the nominal conservative global rank procedure. Its measured finite-reference validation rate is uncertain, and the synthetic injected departure is a simple sensitivity negative control rather than an empirical power estimate. The simulator completed in 17.0 seconds on one thread. The distribution of the maximum is much wider than a single standard normal score, illustrating why cellwise unadjusted thresholds would be misleading.

## Reproduction and limits

Run `bash replay.sh` here. Compile the exact fixed C++ source in a temporary directory, generate the same moment and group files and compare bytes; Python cross-checks the older analytic table and global ranks. [Calibration result](calibration.json) preserves every validation p-value. [SHA256SUMS](SHA256SUMS) records source and evidence identities.

Real E4 diagnostics require a coordinator-authorized closed audit of all 8,000 growth tasks, complete verified family50 inputs and independent replay of the actual identity count trajectories. The exact mean law applies to balanced as well, but its copying discordance alters the variance amplitude. Candidate and shuffled patterns receive separate paired descriptive comparisons. No inference about the actual grid, geometry, criticality or release follows from this calibration. No 51/52 data were read.
