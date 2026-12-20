# REC03 · Marginal geometry after an intervention

Exploratory follow-up to the observed coupling dependence in REC02.
Fix the design before measuring 32 fresh histories (1..32, SeedSequence
namespace 0x52564333, REC01 streams). No confirmation or blind inputs.
Use both roots, both active shocks and the control, g3 through g5 as in
[REC01](../recovery01/PROTOCOL.md). Retain passive arms as descriptive
mechanism controls. Share original branch variates for variance reduction.

For each active shock at g5 test the difference of **mean log gaps** and
the difference of **mean F64** against untreated growth. Each observable
is computed on one graph. Linear differences of expectations do not
depend on how random draws are paired across arms. Realized estimates,
variances and precision can depend on that pairing. These contrasts
measure a residual population shift, not recovery of individual paths.
An effect may vanish in the mean while distributions still differ.

Predictions: the topology shock raises the gap by creating shortcuts and
reduces F64. The memory shock increases F64 through tag reorganization.
Its gap contrast is two-sided without a directional prior. Use two-sided
tests for all four. Require complete records and verified positive gaps.
Average roots within each history. Use 20,000 paired block bootstrap draws
(seed 202612204), central 98.75% percentile intervals, two-sided sign flips
under null symmetry (100,000 draws, seed 202612205, plus-one p) and Holm
over four. Flag an exploratory shift only if the interval excludes zero
and adjusted p <= .05. Exponentiate log contrasts and limits for geometric
mean ratios. Absence of rejection does not establish equivalence. Report
g3 and g4 and passive contrasts as descriptive diagnostics. No outcome
selection or pooling with REC01/02.
