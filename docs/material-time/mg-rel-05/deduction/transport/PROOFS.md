# What can be deduced without fitting an exponent

20 December 2026. All statements below are conditional on the [literal TD motifs](../../../relational_growth_grammar.py). There is no physical clock. The arguments use unit edges. A step selects one of M current edges uniformly and replaces it by a six-edge patch, so M = 1 + 5t from one seed edge. Every old vertex keeps its degree. A global choice of time unit cannot turn these marked-terminal statements into intrinsic dimensions.

## 1. Pure T and pure D separate even under the same asynchronous schedule

Consider the two vertices of the initial edge. Let R be effective resistance between them, L their shortest distance, ρₑ the resistance between the endpoints of a particular present edge, and Iₑ its current under unit terminal injection. For **pure T** almost surely both log R/log M and log L/log M tend to 1/5. For **pure D** almost surely

    1/4 ≤ liminf log R/log M ≤ limsup log R/log M ≤ 2/5
    liminf log L/log M ≥ 1/4.

Thus even two rules agreeing exactly on N, M, degree counts and number of independent cycles can have incompatible terminal growth rates. These are one-sided bounds for D. No existence of a single D exponent or statement about typical vertex pairs is required. This sharpens the [earlier expectation bounds](../../../relational-growth-grammar-bounds.md) for this particular diamond.

**Local bound.** Delete an edge in a pure D graph. Write X for the resistance of the alternative connection between its endpoints, with infinity allowed. Then X ≥ 7/3. Initially X is infinite. An unselected edge cannot get a less resistive alternative when another unit edge is replaced by a D gadget of resistance 3. Indeed the unit-flow energy for any fixed through-current can only increase after minimizing inside the patch. A new lead has alternative X+2, where X refers to the replaced edge. For a new internal diamond edge the alternative is one unit in series with the parallel combination of 2 and X+2. Its resistance is

    1 + 2(X+2)/(X+4) ≥ 45/19 > 7/3.

This proves the induction. Restoring the unit edge gives ρₑ = X/(1+X) ≥ 7/10, including the bridge limit.

**One step.** Replacing a unit edge by a D gadget reduces its conductance by 2/3. If A is the grounded Laplacian and b the incidence vector, the new reduced matrix is A−(2/3)bbᵀ. Multiplying out its rank-one inverse update, or using the [original derivation](../../../relational-growth-grammar-bounds.md), gives

    ΔR = 2 Iₑ²/(3−2ρₑ),       (5/4) Iₑ² ≤ ΔR ≤ 2 Iₑ².

For T there is one terminal backbone. Attached cycles carry no through-current. R=L, and ΔR=Iₑ² is one for a backbone edge and zero elsewhere. For both rules the unit-flow energy identity gives Σ Iₑ²=R. Also |Iₑ|≤1 because a potential level strictly between an edge's endpoint potentials cuts only downhill currents, summing to one. Hence Σ Iₑ⁴≤R.

**Typical growth.** At every step the current edge incident to the first seed vertex is a bridge carrying one unit. The probability of never selecting that position again after any fixed step is zero by the product of (1−1/M). Such selections recur infinitely often, so R increases to infinity. With Y=Δ log R, the inequalities x−x²/2 ≤ log(1+x) ≤ x for x≥0 yield

    D: (5/4−2/R)/M ≤ E[Y | past] ≤ 2/M.
    T: (1−1/(2R))/M ≤ E[Y | past] ≤ 1/M.
    Both: E[Y² | past] ≤ 4/(MR) ≤ 4/M.

The centered increments divided by log(t+2) form martingale differences with summable second moments. To see the convergence directly, take tails with total variance below 2^(−3k). Stopping at the first absolute partial sum above 2^(−k) bounds the probability of such a crossing by 2^(−k), by orthogonality of the stopped differences. Summability gives almost sure Cauchy convergence. Summation by parts then makes the unweighted centered sum divided by log(t+2) tend to zero. Since Σ 1/M = (log t)/5 + O(1) and Σ 1/(MR) = o(log t), the stated exponents follow. Finally R≤L by routing one unit along a shortest path.

[Checks](laws.json) use direct grounded solves before and after each of 1,129 ordered replacements per pure rule through event four. The largest absolute error in the resistance update was below 6×10⁻¹⁴. These are checks on the implementation. The inequalities above give the large-size argument.

## 2. Two distinct ways for the initial topology to persist

Consider a connected graph with M edges and B bridges. Removing a bridge partitions the graph into sides whose **original** degree volumes u,v sum to 2M. For two independent vertices sampled proportionally to degree, the probability of separation by this bridge is 2uv/(2M)². Every path between them must cross it. Therefore the expected number of distinct unavoidable bridges is

    U = S/(2M²),    S = Σ_bridges uv.
    Z = Σ_bridges (u+1)(v+1) = S + (2M+1)B.

This differs from the number of crossing events in a walk and from the fraction of vertices behind small cuts. It counts each separating bridge once even if cuts are nested.

**Exact one-step equations.** Unselected bridges persist. If the separating edge itself is replaced, its two terminal leads are bridges with products u(v+10) and (u+10)v. Their net change to S is uv+10(u+v). There are (u−1)/2 edges strictly on the u side. Replacing any one adds 10v. The v side is analogous. Summing all possibilities contributes 11uv+10M before division by M. Each new T stem also contributes 7(2M+3), since the pendant triangle has total degree seven. Write p for the conditional probability of T after averaging over the selected slot. Using [bridge inheritance](../grammar/PROOF.md) gives

    E[B' | past] = (1+1/M) B + p
    E[S' | past] = (1+11/M) S + 10B + 7(2M+3)p
    E[Z' | past] = (1+11/M) Z + (16M+32)p.

The motif can depend on the chosen slot. All 554 ordered one-step cases through three replacements were checked against deletion of each edge in turn in [laws.py](laws.py).

**Paired implication.** Condition on two post-intervention graphs at size m. Use a common uniform parent slot and a common future motif at every event as in passive replay. Do not condition on future choices. Write Δ for long minus short and Pₐ for the product of (1+a/j) over j=m,m+5,…,M−5. The common source term cancels, even when generated by an evolving untreated control. Exactly,

    E[Δ(B/M)] = P₁ ΔB₀/M
    E[ΔU] = [P₁₁ ΔZ₀ − (2M+1) P₁ ΔB₀] / (2M²).

For fixed m, Pₐ grows as a positive constant times M^(a/5) by summing logarithms. A nonzero initial ΔB gives a signed expected bridge-fraction difference of order M^(−4/5). A nonzero initial ΔZ gives a signed expected U difference of order M^(1/5). This concerns the difference of expectations, not its absolute value on every history, its relative size compared with U itself, or a gap exponent. In particular an absolute difference can increase while the relative effect shrinks. When ΔZ₀=0 only the decaying term remains. For active arms different T probabilities can supply additional forcing.

**Relation to diffusion.** A bridge contributes one unit of resistance if it separates two vertices. Thus U is bounded above by the stationary pair mean resistance. For normalized Laplacian eigenvalues λᵢ that mean is Σ_{i≥2} 1/(M λᵢ). To obtain it, expand the degree-normalized incidence of the sampled pair in an orthonormal eigenbasis. The constant mode vanishes and each other squared coefficient has expectation 1/M. Also a function constant on each side of one bridge gives λ₂≤2M/(uv), hence λ₂≤B/(M U) for B>0. These bounds do not imply that reducing U increases λ₂. The [observed exception](RESULTS.md) shows why.

## 3. A small change in the spectral distribution can accompany a large relative gap change

Restrict this statement to **REC05 passive** replay. In each four-slot block local and far arms exchange the second endpoints by two distinct perfect matchings. Index the four original slots in a block. Their two permutation matrices P and Q differ by rank two because P⁻¹Q consists of two disjoint transpositions. The first endpoint of each slot is common. Under a shared replacement, a discrepancy at the second endpoint passes to exactly one child edge, oriented toward that endpoint in both TD motifs. The remaining five child edges agree. Swap-pop merely moves slot labels. Thus the four current first endpoints are common across arms and the two assignments of the original second endpoints still differ by the same permutation. This uses common future births. Active arms need not satisfy it.

Writing X,Y for matrices of vertex unit columns of the first and second endpoints, each adjacency difference is X(P−Q)Yᵀ plus its transpose. Equivalently this is a congruence of the symmetric off-diagonal block matrix with off-diagonal block P−Q. That matrix has two positive and two negative eigenvalues. Endpoint overlaps cannot increase either count. Adding five blocks gives at most ten eigenvalues of either sign by intersection of the associated nonpositive or nonnegative subspaces. Identical vertex degrees mean the normalized Laplacian difference has the same bounds by diagonal congruence and sign reversal.

For any threshold s the eigenvalue counts below s differ by at most ten. Indeed intersect the below-threshold subspace of one operator with the nonpositive subspace of the change and at most ten dimensions are lost. Exchange the arms for the opposite inequality. Dividing by N bounds the distance between their empirical spectral distribution functions by 10/N. Averaging the counting inequality with the decreasing function exp(−τs) bounds the **absolute** difference of their normalized heat traces by 10/N at every τ≥0. This is the uniform-vertex mean of continuous-time return probabilities. At g5 it is at most 10/6,222 ≈ 0.0016072. The bound tends to zero if the five fixed blocks are followed by arbitrarily much passive growth. It gives no relative bound on a small return probability, a derivative, an individual eigenvalue or the inverse gap. If one arm has a limiting empirical spectral law, the other has the same one under this coupling.

## 4. Extending the composition bound to cumulative substitutions

Use the [active-share envelope](../composition/README.md) at the symmetric focus with no perturbation. Write dᵢ for the difference between expected active D shares starting at D and at T. Let cₜ be the analogous difference in the cumulative fraction of D births. With parent bit A and birth bit Y, the active count changes by 6Y−A. Uniform selection gives E[A]=E[X]. Summing and subtracting the two initial conditions gives

    6t cₜ = Mₜ dₜ − 1 + Σ_{i=0}^{t−1} dᵢ.

All coefficients of the contrasts are nonnegative. Substitution of lower and upper envelopes therefore bounds both estimands. [Directed integer arithmetic](cumulative.py) at scale 10²² encloses every step, then rounds out to eight decimals in [the table](cumulative.csv). At g4 both expected contrasts exceed 0.10. At g5 the bounds straddle 0.10. At g6 and g7 both are strictly positive and below 0.10. This bounds population means for the specified model and cannot replace the registered simultaneous sample intervals or the other tests in G1. The same identity passes the absolute limsup bound 13/424 to the cumulative contrast by averaging. A proof of complete loss of root influence would need a stronger argument.
