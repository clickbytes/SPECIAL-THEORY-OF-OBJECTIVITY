# Prospective same-flip-probability mechanism test

21 December 2026. Following the exploratory E4 same-f contrasts, fix
q,epsilon pairs (.10,.10) and (.70,.30) at f=.09, (.20,.20) and
(.80,.80) at f=.16. New independent family 0x51344652, histories 1–32.
Both roots and g6, with common physical slot and neighbor uniform
streams. Use a categorical branch draw: flip if u<f, copy if
f<=u<f+r, otherwise inherit, r=(1−q)(1−epsilon). This has the same
one-step marginal kernel as native symmetric growth; common flips
give a more targeted coupling across rates. Verify against independent
native graph updates on g3 and native mask on first/last histories.
Identity uses the same flip draw with copy disabled, so equal-f
identity graphs and matched exact/age shuffle controls must agree
pathwise when diagnostic words are shared. Candidate is evaluated
with each cell's own exact and age-stratified shuffle; all strata
must preserve counts. Use native degree-preserving disturbance and
F64 smaller-side-union mask. Report all complete and failed histories.
Primary four comparisons are average of root-specific paired benefits
(high copy minus low copy) for each f and shuffle. Report the eight
root-specific differences separately. Practical equivalence margin
±.02 follows the previous registered ordinary mechanism study.
Use simultaneous Bonferroni Student intervals over all 12 columns,
with exact paired sign diagnostic (secondary). Fixed n32 for exploratory
transfer, no formal power guarantee. No change to native E4 or family
51/52. This prospective study tests difference versus a practical
margin; a small nonzero effect can coexist with equivalence.

## Mechanical input serializer correction

The first invocation imported the earlier target-study helper that uses
a NumPy uint8 sum for active D counts. A runtime overflow warning
occurred before outcomes were inspected. The run was interrupted and
the separately recorded upstream correction 4d5549aff1 integrated.
The source helper's graph, perturbation and F64 routines are unchanged.
All seeds, test margins and estimator remain identical. Retain any
pre-correction records if created and regenerate the entire cohort.
