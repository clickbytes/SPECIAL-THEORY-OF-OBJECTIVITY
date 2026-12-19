# Why local degree normalization produces little extra composition drift

**Status — analytical consequence of the frozen MG4 grammar and interpretation of completed cheap-stage records.** No new growth, diffusion, spectral or projector calculations were performed. The active focused full-depth stage is a separate experiment.

The immutable cheap checkpoint is [STO commit `0e597aa`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/0e597aaafa02b561f5b089a44cd11fc94134200a), [SESSION.json](SESSION.json), with evidence manifest SHA256 `51779f123f9ffb015e9769ad4f303a6e2d63a99c47dd8b0205a8ed93b799b4b9`. The measurements below are from [cheap-results.json](cheap-results.json) (SHA256 `30a97421fbd723876acb015f76d0f29dffbac85816387a6edde02dbe11a1d3a7`) and [drift-summary.json](drift-summary.json) (SHA256 `810e3c99e6ed6941d4f172f72fe03d6f31ded00086ee39d39bf4e651e21551a1`). The graph/tag rules are in [PROTOCOL.md](PROTOCOL.md), [successor.py](successor.py) and the [D/T grammar](../relational_growth_grammar.py). The [independent audit](audit-extension.json) verified the 2,040 cheap rows and 816 bridge audits.

## Exact structural restrictions

Let t be the growth event count, M=1+5t the active edge count, N=2+4t the vertex count, a_e∈{0,1} the edge tag and k_e=d(u)+d(v)−2 its line-graph degree for edge e=(u,v). The two original degree-one vertices persist. Every replacement preserves the degrees of existing vertices and adds exactly two degree-two and two degree-three vertices. Each patch has six identically tagged edges. Both gadgets attach to the old endpoints through degree-three new vertices. Inside the D patch the four non-terminal edges all have k=3. Inside T their degrees are 2,3,3,4. These facts restrict graph/tag feedback even though D and T are topologically different.

Write H=Mδ for the conditional unbalanced-copy interface sum. For two incident edges e=(u,v), f=(u,w), k_e−k_f=d(v)−d(w). The term (a_f−a_e)(1/k_e−1/k_f) is zero whenever the two tags match or the two opposite endpoints have equal degree. Excluding the two original degree-one endpoints, only an interface between opposite endpoint degree two and three can contribute. At a shared vertex u of degree m, let n_j count incident edges to opposite degree j and let D_j be their D-tag count. The exact contribution of all such pairs at u is

\[
H_u=\frac{n_2 D_3-n_3 D_2}{m(m+1)}.
\]

There is an additional stronger constraint. For any non-root vertex u, let c_u be the tag of the gadget that created it. Because every later replacement incident to u attaches a degree-three neighbor, every present incident edge to an opposite degree-two neighbor must have remained untouched since u was born. Its tag is necessarily c_u. Thus D_2=n_2 c_u, giving

\[
H_u=\frac{n_2}{m(m+1)}\sum_{e=(u,v):d(v)=3}(a_e-c_u).
\]

Only a new tag differing from the vertex's birth tag can generate these terms. T-born vertices contribute nonnegative terms and D-born vertices contribute nonpositive terms, apart from the explicitly separate degree-one boundary pairs. The local normalization can favor a newer opposite-end degree-three tag over the retained birth tag. It has no built-in sign preference for D or T. The counts and ages of the two kinds of interfaces can differ due to the gadget topology, so this is not a D/T exchange symmetry of the complete growing graph.

The immediate update of H is also constrained. All old edges other than the selected edge keep their line-graph degrees. Remove the selected edge's interface terms and add only terms between the two new terminal edges and old adjacent edges. The internal patch terms vanish because all six tags are identical. The terminal edges have the same line-graph degrees for either gadget. Conditional on the old graph, selected edge and new tag, the H update uses only those local endpoint neighborhoods. Differences between D and T internal topology influence later events through adjacency and degrees of newly available edges, rather than an extra immediate contribution from their internal geometry.

There is a useful exact degree-weighted accounting identity. The total line-graph degree is Σ_e k_e=16t. Let S=Σ_e a_e and W=Σ_e k_e a_e. For selected old tag A and new birth tag B, the patch has total line-graph degree k_e+16. Therefore ΔS=6B−A and ΔW=(k_e+16)B−k_e A, so

\[
\Delta\left(W-\frac{16}{5}S\right)=\left(k_e-\frac{16}{5}\right)(B-A).
\]

A replacement with unchanged tag creates no immediate excess degree-weighted tag imbalance. This identity concerns degree weighting, while δ uses reciprocal-degree interface contrasts. It does not imply δ vanishes whenever W and S are approximately proportional.

## Exact bound on possible composition feedback

For m=2 or m=3, |H_u|≤n_2 n_3/[m(m+1)]≤1/6, regardless of tag values. The two degree-one opposite-end incidences contribute at most 2/3 each to |H|. This follows by bounding the inverse-degree difference by 1/(m−1)−1/(m+1) and counting at most m−1 other incident edges at their common vertex. At t≥1 this yields the deterministic bound

\[
|\delta|\le B_t=\frac{4t/6+4/3}{1+5t}\longrightarrow\frac{2}{15}.
\]

For fixed q<1 and ε>0, the existing drift identity gives inward conditional mean drift outside

\[
\frac12-\frac{1-\epsilon}{2\epsilon}B_t\;\le x\le\;\frac12+\frac{1-\epsilon}{2\epsilon}B_t.
\]

The asymptotic drift-neutral range allowed by this conservative bound is [.30,.70] at ε=.25 and [0.4333…,0.5667…] at ε=.50. At ε=.25, x=.75 would require δ=1/6, which is higher than the large-t structural maximum 2/15. Thus this neutral kernel cannot have zero conditional mean drift at such a high D fraction at sufficiently large size with ε=.25. The restriction concerns drift and does not establish a stationary distribution, concentration, or a limiting geometry. Taking conditional expectations and comparing the resulting scalar recurrence also bounds asymptotic ensemble mean limsup and liminf within the same interval for fixed q<1, ε>0, since the innovation damping product tends to zero and B_t converges. Individual histories may transiently go outside the interval.

This bound alone is far too loose to explain the measured |δ| of order 10⁻⁴. The exact local formula identifies two distinct possible reasons for the much smaller net sum. Qualifying degree-asymmetric, unlike-tag interfaces may be uncommon. Alternatively, positive T-born and negative D-born interface contributions may cancel. The existing summaries contain signed δ and its integrated drift, without the absolute interface masses needed to distinguish these mechanisms.

## Comparison with the observed controls

All quantities below use the g7 checkpoint, means over six histories in each root class, with 95% paired whole-history bootstrap intervals where shown.

| q, ε | Candidate δ, T / D root | Candidate cumulative interface drift, T / D root | Candidate active root gap | Balanced active root gap | Identity active root gap |
|---|---:|---:|---:|---:|---:|
| .75,.10 | +.000270 / −.000287 | +.000873 / −.000928 | .48374 | .48399 | .47910 |
| .75,.25 | +.000224 / −.000255 | +.001226 / −.001829 | .15846 | .15904 | .14103 |
| .50,.25 | −.000044 / −.000126 | −.000168 / −.002472 | .01847 | .02208 | .00189 |
| .25,.50 | −.000086 / −.000098 | +.000539 / −.002926 | .00027 | .00082 | .00343 |

At (.50,.25), the candidate cumulative interface terms have intervals [−.002720,.002350] and [−.006157,.001171]. Innovation terms have means +.27920 and −.30841. The residual between realized and summed conditional drift is a martingale sum, with large finite-history means +.21529 and −.17632 here. Thus it is inappropriate to interpret the difference of the two measured cumulative drift components as a deterministic prediction for an individual sample. The weak interface contribution compared with symmetric innovation is nonetheless directly visible in the recorded conditional expectations.

The candidate, balanced and identity controls all meet the predeclared common-composition equivalence screen and cheap gate at (.50,.25). Their measured root gaps are consistent with the symmetric null's expected gap .03233 at this size. Identity has an even stronger pathwise property. With identical edge-index and branch streams, the two identity root histories have exactly complementary event/tag sequences. Their fair-root active-share average is .5 at every checkpoint, which the independent audit verifies. This is a direct consequence of identity dynamics and does not imply geometry is complementary across root labels.

For (.50,.25) the candidate's active D-share difference relative to balanced is +.00407 [.00033,.01002] for T-root, +.00047 [−.00085,.00207] for D-root. Its disturbed F64 advantage over balanced is +.00429 [.00003,.01123] and +.00006 [−.00188,.00222]. The corresponding differences versus identity are −.00584 [−.02646,.01354] and +.01334 [−.00194,.03344]. These incremental effects are small or unresolved compared with the candidate's matched-shuffle benefit of +.12739 [.11798,.13433] and +.13102 [.12548,.13714]. Both roots show favorable bridge trap reduction through the half-graph cutoff. The order effect measured by composition-matched shuffling may coexist with a weak degree-conditioned composition effect. The cheap-stage evidence establishes no requirement for the unbalanced topology-copy kernel in producing that ordering. Adjacency tag correlations themselves were not directly quantified in these summaries, so one should distinguish the demonstrated growth-order effect from an inferred correlation statistic.

## Subsequent discriminator

After the current full-depth work, the first useful analysis of the frozen histories is deterministic replay of the saved birth sequences on the source edge-index stream, with vertex birth tags and edge ages retained. At each existing checkpoint (and cumulatively over growth) record the positive mass P=Σ_{c_u=0}H_u, negative magnitude Q=−Σ_{c_u=1}H_u and the degree-one boundary term separately. Also record the count of unlike-tag adjacent pairs, the subset whose opposite degrees differ, and P+Q normalized by M. Then δ=(P−Q+boundary)/M. A small normalized P+Q measures scarcity or low weight of qualifying interfaces, whereas substantial P+Q with a small |P−Q|/(P+Q) measures cancellation. This analysis uses existing histories and no new stochastic growth choice. The age and degree-class breakdown would show whether the local replacement constraint is the dominant explanation.

If a fresh causal test is warranted after that decomposition, the cleanest intervention is a sign-reversal local copy kernel with matched global off-diagonal move rate. For adjacent edges e,f define off-diagonal probabilities

\[
K^+_{ef}=c/k_e,\qquad K^-_{ef}=c/k_f,\qquad K^0_{ef}=\tfrac12(K^+_{ef}+K^-_{ef}),
\]

with self-loop probability filling each row to one and c=1/4. The degree cap k_e≤4 makes each row nonnegative and stochastic, including the reversed kernel. The off-diagonal transition rate averaged over uniformly selected edges is identical for all three on the same graph. Their conditional composition-copy drifts are exactly +cδ, −cδ and zero. The test retains the same symmetric innovation and tag inheritance rule, requires no target D fraction or global geometry objective, and gives a genuine sign discriminator rather than changing the neighbor preference toward D by definition. It would be a separate D5 model/control family within the D6 genealogy bound. Compare both roots, fixed parameter pairs and exact composition shuffles and retain the same full geometry gate. Record that acceptance varies by selected edge even with equal total rate, and that graphs evolve differently between branches. This proposal has not been run or added to the active campaign.
