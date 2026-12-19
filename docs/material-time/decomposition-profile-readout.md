# MG06 diagnostic — finite decomposition profiles

2026-12-19 · COMPUTED. [Frozen protocol](decomposition-profile-protocol.md) · [Code](decomposition_profile.py) · [Results](decomposition-profile-results.json). The calculation covers the complete 618 graph isomorphism classes across n=8,10,12,14 supplied by the [coherent finite-size study](coherent-size-readout.md). It checks the graph decomposition criterion from the [entropy theorem](hyperfinite-entropy-bound.md) without assigning it the status of an emergent geometry test.

## Exact validation and results

For each graph and R=2,4,6, maximized retained edges over all partitions into connected blocks. The recursion was compared against an independent unrestricted set-partition enumeration in 225 small cases (70 labelled n=6 graphs plus 5 n=8 classes at three R). All agreed. Every class passed integer, monotonicity and lower-bound controls. The R=2 cut is exactly n for all tested cubic graphs, so that component size gives no discrimination on the current catalogue. Relative correlations with constant quantities are unavailable; a numerical correction explicitly detects constant vectors rather than accepting floating roundoff as variance. No protocol change.

| n | b | R | mean cut/n classical | L | A |
|---:|---:|---:|---:|---:|---:|
|8|0|4|.4674|.4674|.4987|
|10|0|4|.5586|.5586|.5958|
|12|0|4|.5323|.5323|.5765|
|14|0|4|.5919|.5919|.6447|
|8|4|6|.5000|.4678|.4846|
|10|4|6|.4000|.3875|.3961|
|12|4|6|.3333|.3602|.3733|
|14|4|6|.4286|.4515|.4678|

The A rule gives larger mean cut fractions at R=4 throughout the b=0 sequence, consistent with a stronger preference for high move degree and compact well-connected graphs, not easier separation into bounded pieces. At n=14, b=4,R=6, the probability of cut/n≤.49 is 1.000 classical to displayed precision, .6754 for L, .5316 for A. At R=4 and the same threshold the corresponding probabilities are approximately 0, .0002 and 0 to four decimal places. Dependence on R is pronounced in this small range.

Multiplicity-weighted correlations at n=14 for R=6: cut vs mean distance −.8211, vs conductance +.6845, vs move degree +.6943, vs F +.3907. Thus easy decomposition on these small graphs is associated with longer distances and lower conductance; it can also signal compact clusters joined by sparse bridges. It cannot independently select a continuum geometry. The finite profiles do not establish or test the asymptotic suppression rate because n is tiny, R is comparable to n, and L/A are ground-state rather than fixed-temperature distributions.

## Reproduction

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 600 python decomposition_profile.py > /tmp/mg-decomposition-replay.json
cmp decomposition-profile-results.json /tmp/mg-decomposition-replay.json
```

Final two calculations byte-identical. Protocol SHA-256 `a9ec1a61b75d96db2990943bdfc079475e39adc8a8b70663cbb6d46ae68254f9`; code `880eb929cf6ba22cd59ec931705999121d203fa0acd9466cd0b089c38d680bbb`; result `b5f41c748513b2c17593c1b124567ae5a10439f452122c895ef9abaa45648ab7`. Source hash embedded in JSON. Exact partition checks are independent of the connected-block implementation. No stochastic uncertainty; probability errors inherit the original solver tolerances.

**Decision:** retain the cut profile as an additional geometric diagnostic, not as a target action. MG06 still requires large unbiased dynamical samples with dimension, distance, localization, conductance and scale persistence jointly validated. This result is an observational diagnostic of finite models, not a new physics claim.
