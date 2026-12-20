# A model-specific Monte Carlo null test for identity moment trajectories

20 December 2026. Generic simultaneous interval procedures remain
under-calibrated in several identity fluctuation regimes. For the
identity rule, the exact finite count transition is known, so a separate
model-specific null comparison can avoid estimating an unknown
distribution with eight empirical histories.

Before new simulations freeze f=1/8, single D root, g3/g5/g7, independent
history count n=8 and n=32. The statistic is max absolute deviation of
the nine empirical first/second/fourth moments from the analytic means,
divided by their model standard errors from the first eight moment
recurrences (all scales fixed independently of simulated histories).
The two oppositely seeded roots under common identity draws are one
independent history, not two. Generate 32,000 fresh independent
count-only histories with new namespace 0x5143414f. Split the first
16,000 solely into reference groups, the remaining 16,000 solely into
null-validation groups. Each group retains all three sizes. Use
p=(1+# reference statistics >= observed)/(1+B) with no interpolation
of tied ranks. Under the specified identity null the rank is
exchangeable with the reference statistics and conservative with ties;
the independent validation estimates conditional operating behavior
of this finite reference sample. Report rejection at .05 with exact
pointwise Monte Carlo intervals and retained statistics. Compare the
already published symmetric E2 baseline (eight histories) as a separate
retrospective model diagnostic, no independent inference on it. This
is a global lack-of-fit test of the identity count law, not an
equivalence interval or a universal candidate/geometry test.
