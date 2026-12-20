# REC01 · Perturbations during growth

Exploratory design frozen 2026-12-20 before observing outcomes, based on
9bb49525. Separate from [MG5](../PROTOCOL.md), no use of validation
histories. Eight independent histories h=1..8, SeedSequence([0x52564331,h,s])
for s=0..6 in order of parent slot, inheritance, innovation, neighbor,
permutation, rewiring and probe sources. Pair roots and arms within history.
Use single-edge TD, candidate q=.50 and a=b=.25, uniform edge selection,
swap-pop then append, sorted neighbors. Share random variates across arms,
including future slot choices.

At g3 (216 edges, 174 vertices) fork an untreated control, a uniform active
tag permutation and a topology perturbation of 11 simple connected switches
on 22 distinct slots retaining tags by slot. For each perturbation also
replay the **control** future motif births at the same slots. These passive
arms distinguish feedback from propagation of the original defect through
growth. Replaying a birth is an intervention, not another candidate history.
No replacements for failed histories. Save failures and withhold affected
family estimates if any paired cell is missing.

## Decisions fixed in advance

Measure g3 after intervention, then g4 and g5. At each size use radii
1,2,4,8,16 and the same 174 original vertices. Geometry error D is the
Frobenius norm of the arm minus control ball-volume matrix divided by
the control matrix norm. Compute differences before averaging across
anchors. Zero g3 memory geometry and zero replay-memory geometry are
required controls. Define T as fraction of active slots whose tag differs
from control. Slot identity measures lineage coupling, not graph distance.

Two primary effects, negative in the predicted direction of active recovery:

1. Topology feedback at g5, D(topology) minus D(topology_passive).
2. Memory feedback at g5, T(memory) minus T(memory_passive).

For a recovery signal require a negative simultaneous interval **and**
a negative simultaneous interval for the corresponding active error change
from g3 to g5. No tolerance widening. Positive feedback contrasts show
excess error relative to replay. Mixed signs or intervals crossing zero
leave the corresponding claim open. An unchanged control or no initial
shock cannot demonstrate recovery. These finite-size diagnostics cannot
establish an attractor.

Average the two roots within each history. Bootstrap 20,000 paired whole
history means using default_rng(202612201), central 98.75% percentile
intervals for each of the four contrasts (Bonferroni family 95%). Report
raw means by root, all history values, two-sided exact sign flips over 256
patterns and Holm over four. Require Holm p <= .05 for both contrasts of a
positive recovery verdict. Sign flips assume null symmetry. Eight histories
are exploratory and percentile intervals may undercover.

Secondary only: memory geometry transmission at g4 and g5, interface and
active composition, F64, independently checked normalized gap, volume over
64 common uniform vertices. Compare g3 tag mismatch times 216/M and
g3 sampled-volume relative error times 174/N as heuristic fixed-footprint
benchmarks. No inverse-size law is assumed for gap or anchors. Never
normalize memory geometry by its zero g3 value. Reserve diffusion exponents
and longer follow-up for separately calibrated work.
