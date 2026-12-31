# R03J · Can a local rule produce the common low-frequency limit without quotas?

2026-12-31. Follow-up to R03H. The six-bond experiment imposed exact balance. Remove all quotas and do not assign a common tensor to any bond. Hypothesis: independence of update probabilities from the current orientation, with a generating set, protects a common limiting stiffness even for strongly unequal probabilities. Identify the physical input still doing the work. Test the order of limits (first homogenize each finite periodic sample as wave number goes to zero, then grow its length). No claim for fixed nonzero wave number, 3D space or actual particles.

Each successive spatial link takes an orientation g in the proper signed permutation group in dimension three. The base compliance B=O diag(1,1/4,1/25) Oᵀ is R3 from R03H. Give the link compliance g B gᵀ. A step multiplies g on the right by I or a right-handed quarter-turn around coordinate axes x,y,z. Use these four kernels:

1. quarters (1,1,1,1)/4,
2. skew (50,44,5,1)/100,
3. subgroup (1,1,0,0)/2, starting at I or uniformly on its reachable subgroup,
4. hold: same as skew, but at I execute the step with probability 1/4, otherwise stay at I. Count a holding link as a whole link.

Determine reachable classes, stationary weights and exact limiting tensors. Compare the sound speeds from the inverse mean compliance. Test invariance under varying state-independent probabilities with fixed support, and under positive changes of the base eigenvalues. Give a counter-control for a small state-dependent change. Calculate the exact finite mean square Frobenius deviation of the sample mean compliance from its own stationary value for a stationary start. Check the formula by explicit small-length paths and independent Monte Carlo.

For each law draw 1024 independent prefixes out to 65536 links, separately starting at identity and at stationarity. Save the summary at lengths 16,64,256,1024,4096,16384,65536. Use PCG64 seeds [20261231,41,law_index,start_index] zero based in the order above. Reuse prefixes across lengths only, never choose seeds by outcome. Store empirical mean and standard error of squared tensor deviation and relative acoustic speed spread (max minus min divided by mean), also quantiles 5%, 50%, 95%. Flag stationary Monte Carlo discrepancies over 5 estimated standard errors for investigation. Check agreement of the end spread with the exact limit to absolute tolerance 0.05. These are engineering checks, not confidence claims about physical sources. Record the group averaging premise, counterexamples and exact distinction between statistical symmetry and an individual finite sample. No physical equality is assumed as evidence.
