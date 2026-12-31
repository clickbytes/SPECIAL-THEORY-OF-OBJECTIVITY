# MIDDLEGROUND III · Which measurements can separate the models?

31 December 2026 · [Material time](../../material-time.md) · [Reproduction and scope](REPLAY.md) · [Integrity manifest](SHA256SUMS) · [MG5 graph audit](../mg-rel-05/deduction/h202-gap-review/README.md)

**A common clock reading has several explanations.** A reparametrization of an entire autonomous experiment leaves its internal comparisons unchanged. A change to a subset of processes, a dispersion relation or a composition-sensitive coupling can have observable consequences. This checkpoint found tests of those consequences and no new empirical departure from relativity.

## Start with the experiment

1. **Can identical electronics hide a factor of nine?** A shared linear gain cancels in a ratio. In [the historical muon counts](SURVIVAL.md), the corrected lower-to-upper ratio is 0.72145. Under the historical selection assumptions, an unchanged laboratory decay rate gives at most 0.05631. Without new particles the implied *relative* normalization would have to exceed 12.8. The scans show an explicit concern about gain drift. There is no independent measurement of the full transfer function here.
2. **Can we remove instrument drift?** The [companion ion and clock study](https://github.com/clickbytes/time-matters/blob/68b246bff08278ac7532a038fac933e3ab6365bf/reviews/mg3-clock/README.md) found balanced 16- and 24-block schedules. Its [promethium control](https://github.com/clickbytes/time-matters/blob/68b246bff08278ac7532a038fac933e3ab6365bf/reviews/mg3-clock/CURRENT.md) varies cooler current at a single nominal boost. The second speed remains missing. Our [correlated-noise replay](TRANSFER.md) shows a variance reversal and an exact ambiguity for a bias that follows only the science carrier.
3. **What can falsify the proposal in this repository?** The [project statement](../../../README.md) separates invariance under changes of description from the composition response O6. If a model permits a zero response, a null measurement alone cannot exclude that entire family. A specified nonzero response, a sign prediction, or a required relation between two responses can fail. The [EUREKA R616 comparison](https://github.com/clickbytes/EUREKA/blob/d62c4fb6cc931cb652dcf16da99496e020b905c7/experiments/R616/NOTES.md) tests signed clock and force changes. [Bracketing the force sample](https://github.com/clickbytes/EUREKA/blob/d62c4fb6cc931cb652dcf16da99496e020b905c7/experiments/R616/BRACKETING.md) reduces the worst timing term 9.75-fold at a tenth of a gate interval under the assumed curvature bound. The contrast also kills affine physical signals. A matching scalar law survives. No actual joint time series was fitted.

## The most discriminating mathematical test

At a common velocity a clock compares stationary phase lags. A smooth correction shared by all levels cancels even with perfectly measured absolute gaps. With rest energies 3 and 4 and speed 0.6c, [one explicit alternative](PHASE.md) gives the same gap 0.8 while changing the light state's momentum in energy units from 2.25 to 2.175. At common momentum 3 its energy gap is 0.744912 versus 0.757359. The alternatives disagree in a measurable *kind* of quantity. These numbers are constructed examples.

| Question | Answer and evidence |
|---|---|
| Can energy addition alone remove that ambiguity? | [Only for sufficiently constraining composition relations](PHASE-REVIEW.md). A common mass contribution is distinct from a measured energy gap. |
| What if both gap functions are known? | [Calibrated strictly convex branches](STABILITY.md) are fixed on the covered ball by the two conventional records. See [independent derivation checks](STABILITY-REVIEW.md). |
| How bad can finite errors be? | [Sharp continuous leading term](OPTIMAL.md), [endpoint checks](ENDPOINT-REVIEW.md) and [arbitrary split](SPLIT-REVIEW.md). For fixed unequal levels a [uniform fourth-order rest constraint](QUARTIC.md) halves the leading coefficient. |
| What if there are finitely many samples? | [Interior estimate](MESH.md), [exact interlaced counterexample](INTERLACE.md), then [matching worst-case order](GRADIENT.md). For fixed rest energies 1 and 2, the worst one-dimensional inner error across allowed nets has order $(D+h^2)\log(1/(D+h^2))$ for gap budget D and mesh radius h. |
| Will another orbit or free fall suffice? | [Orbital offsets](ORBIT.md) can hide a change. [Universality of fall](FALL.md) admits a common correction in an explicit static model. See [the review](FALL-REVIEW.md). |

The comparisons assume calibrated momenta, energies and velocities. Inferring momentum from the relativistic dispersion being tested would hard-code the answer. The first actionable feasibility question is whether one setup can establish both kinds of transition **without** that conversion, while controlling recoil, preparation, overlap, loss, source and detector. A second question is how much independent knowledge of the rest energies is available. The stated inverse bounds require it.

## A mechanism for agreement, and ways to break it

[Mode counting](SPRINGS.md) rejects the shortcut from a single shared pole to three equal speeds. [Periodic cells](CELLS.md) retain three acoustic fields. A [fine tuning](TUNED.md) delays their dispersion split, yet the [all-band calculation](CROSSINGS.md) excludes a shared positive frequency at the same twist for both selected examples. [Stretching and repeating](STRETCH.md) have different consequences. The [two-dimensional tests](PLANE.md) show how equal histograms can conceal different responses.

[Genuinely mixed fields](MIXED.md) exhibit nine exact [paired spectra](DOUBLETS.md) in the sixty six-link classes. [Tilting the reflection](TILT.md) tests their stability. A [random spatial rotation rule](WALK.md) yields three equal limiting speeds even with skew commands when its state-independent increments generate the symmetry group. Preferential residence in one state gives 12.04% limiting spread in the tested example. Restricting the reachable orientations gives 47.73%. This mechanism presupposes a group action, inertia, space and evolution time. Boost symmetry, physical units, ageing and the physical value of c remain separate questions.

![Finite-chain speed spread, including the two failing controls](walk.svg)

## What changes in the existing MG5 evidence?

[Exact whole-graph counting](../mg-rel-05/deduction/h202-gap-review/README.md) corrects three volume-window decisions from 32-source sampling. All 64 g6 candidates fail the four-radius requirement. All 64 g7 candidates pass it. The threshold itself grows with graph size. This establishes access to a measurement window, without determining a critical exponent or a phase transition. The numerical gap comparison on h202 supports further review. No production task, held-out pool, theory rating or native claim was changed.

## Next decision

First obtain the response calibration and actual time tags for matched clock and force observations. In parallel ask whether a single preparation supports independent momentum and velocity matching. A compatible pair of gaps would constrain the convex class above. A reproducible signed residual outside the full nuisance envelope would challenge a specified common-response law. Neither result by itself selects a unique ontology. Review the mathematical derivations independently before using them to plan an experiment.
