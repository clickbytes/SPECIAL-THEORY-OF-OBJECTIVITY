# REC02 · Does tag persistence depend on the pairing of randomness?

Exploratory follow-up motivated by [REC01](../recovery01/PROTOCOL.md).
Freeze before measurement. Retain the original verdict. Use a new namespace
0x52564332 with h=1..32 and REC01 stream indices, adding stream 7 for a
conditional uniform rank. Neither family 51 nor 52 is involved.

Use both roots and the g3 permutation only. Share control, permutation,
slot choices and passive replay across two ways to couple the post-shock
births. The original coupling shares all branch events. The alternate
uses a common quantile for the two Bernoulli laws conditional on each
arm's graph and selected slot. With parent bit x and neighbor mean y
(use x when isolated), P(D)=.5x+.125(1−x)+.375y. If the control birth
is D draw U uniformly below its probability, otherwise above it. This
reconstructs a marginal uniform U and leaves the control path exactly
fixed. Set the alternate birth to D iff U is below its own probability.
This minimizes instantaneous disagreement for the two given probabilities
without optimizing any later outcome. Marginal transition laws are equal.
No use of future draws in that decision.

Prediction: shared quantiles reduce g5 active-slot tag mismatch versus
shared branch events. Primary effect = quantile minus original mismatch
at g5. Secondary diagnostic = same difference for REC01 anchored volume
error. Report both roots and paired-history means. Use 20,000 paired
bootstrap resamples with default_rng(202612202), central 97.5% intervals
and two-sided sign-flip Monte Carlo (100,000 draws, seed 202612203,
plus-one counts, Holm over two). Negative primary interval and Holm
p <= .05 indicate coupling sensitivity. Require all 32 paired histories.
Check g3 zero geometry difference, exact common control births and
deterministic passive survival. Report passive and active errors separately.
These estimates concern paired paths and cannot establish differences
in marginal growth laws or physical memory. No selection of a preferred
coupling from the outcomes.
