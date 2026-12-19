# MIDDLEGROUND — asymptotic chain obstruction for logarithmic-subset causal growth

2026-12-19 · DERIVED / CONDITIONAL, independently reviewed 2026-12-19 by the MG03 worker. This extends the [Gaussian CSG experiment and upper bounds](causal-csg-readout.md) to a proposed matching lower bound and all finite chain fractions. Prior art: Rideout–Sorkin [CSG dynamics, eqs. (11)–(12), §4.5](https://arxiv.org/abs/gr-qc/9904062); the class of fast-decreasing couplings itself is established. No novelty or priority claim. No empirical finding.

## Assumptions and result

At each birth l (l earlier vertices), independently sample subset size K_l with probabilities proportional to binom(l,k) exp[-γ k(k−1)/2] for constant γ>0, then choose a uniform subset of K_l older vertices and take its causal past closure. The selected subsets at different births are independent. Same-birth selections need not be independent. This is a fixed CSG coupling sequence, projectively consistent in natural birth labels. Causal order is supplied as a type of relation, no reference metric. Let q=exp(−γ). Claim: for vertex labels i_n/n→u>0, j_n/n→v>u with u/v≠q, we have

    Pr(i_n precedes j_n) → 1 if u/v<q, and → 0 if u/v>q.

It follows that the fraction of r-element subsets forming chains converges in probability, for every fixed integer r≥2, to q^{r(r−1)/2}. In particular pair fraction →q and three-chain fraction →q³. The 1+1 uniform diamond (permutation order) has expected pair fraction 1/2 and three-chain fraction 1/6 and concentrates on these limits. No fixed γ in this CSG family can match both since q=.5 implies q³=.125. This is an asymptotic exclusion of these two jointly specified statistics, not of all causal-set dynamics or finite-size approximations.

## Concentration of subset size

The unnormalized weight ratio is

    w_l(k+1)/w_l(k) = (l−k)/(k+1) exp(−γ k).

For l on any fixed macroscopic interval [un,vn], 0<u<v≤1 (use [un/2,vn] for labels approaching u from above or below), the ratio at k=(1−ε)log n/γ is n^{ε+o(1)} and decreases monotonically with k; at (1+ε)log n/γ it is n^{−ε+o(1)}. For a strict intermediate margin (e.g. ε/2), iterate these ratio bounds outward over Θ(log n) steps. This makes the mass at k below (1−ε)log n/γ or above (1+ε)log n/γ bounded by exp[−c log² n] times harmless polynomial factors, uniformly in l on the interval. The same bound controls the mean tails (K_l≤n). Hence E[K_l]=(1+o(1))log n/γ uniformly, and for K0=floor((1−ε)log n/γ), Pr(K_l≥K0)=1−o(1). No assumption on simultaneous edge independence is needed.

## Upper bound (existing MG03 result)

Write p_l=E[K_l]/l. Expected directed path count from i to j is p_j Π_{i<l<j}(1+p_l), since each directed path uses one selected edge from each distinct target birth. Thus Pr(i≺j) is at most that expectation. For macroscopic i/n→u,j/n→v, log of the expectation is at most

    [−1 + log(v/u)/γ + o(1)] log n.

If log(v/u)<γ this tends to −∞. This gives the earlier pair/triple upper bounds.

## Lower bound (new proposed extension)

Fix u,v with log(v/u)>γ. For a fixed starting vertex i_n, let D_l count the vertices among the first l that are either i_n itself or descendants of it. Just before birth l there are l earlier vertices, and the next vertex joins the descendants exactly when the selected subset intersects this set of size d=D_l. Conditional on the entire history, the success probability is

    h_l(d) = E[1 − binom(l−d,K_l)/binom(l,K_l)]

with the numerator zero if K_l>l−d. For any K0 as above,

    (1−o(1)) [1−(1−d/l)^K0] ≤ h_l(d) ≤ min(1,d E[K_l]/l)

uniformly in l in our macroscopic interval. The lower bound is sampling without replacement; upper is the union bound. The process increments by exactly one on success. Use the notation M=floor(log n), D=floor(n/(log n)^2), B=floor(n/log n); integer rounding is immaterial for large n.

Choose fixed times u<u0<v1<v2<v3<v such that log(v1/u0)>γ/(1−ε) for suitably small fixed ε; such choices exist by the strict inequality. Consider four stages.

1. **Seed growth:** while d≤M and births l=i_n+1,…,floor(u0 n)−1, the lower bound is ≥c d log n/n with c>0 independent of n. A comparison process with exactly these probabilities has expected waiting time to M at most C n log M/log n=o(n), by summing geometric waiting means over d. Couple with independent uniform random variates per birth; the actual process reaches M no later in stochastic order until the end of the interval. Markov's inequality gives D_{floor(u0 n)}≥M with probability tending to one.
2. **Multiplicative growth:** while M≤d<D and l∈[u0n,v1n], we have K0 d/l=O(1/log n). Uniformly, h_l(d)≥(1−ε−o(1)) (log n/γ) d/l. The conditional mean increment of log D is h_l(d) log(1+1/d)≥(1−ε−o(1))log n/(γ l), since d≥M. Its conditional variance is at most h_l(d)/d²≤C log n/(l d)≤C'/l. Stop the increments when d reaches D (or set them to zero on the initial failure event D_{floor(u0n)}<M). The sum of centered stopped increments is a martingale with variance O(1). On the event of starting with d≥M and not reaching D by v1n, the total conditional drift is at least [(1−ε)/γ log(v1/u0)+o(1)] log n, exceeding (1+δ)log n for some δ>0. The actual change in log D is ≤log n. Chebyshev's inequality for the martingale therefore bounds the probability of this event by O(1/log² n). Thus D_l reaches D with probability tending to one by v1n.
3. **Intermediate growth:** for D≤d≤B and l∈[v1n,v2n], K0d/l is bounded above by a finite constant depending on u,γ. On this interval 1−exp(−z)≥c_1 z for a fixed positive c_1. Hence h_l(d)≥c_2 d log n/n. The expected comparison waiting time from D to B is at most C n log(B/D)/log n=o(n). Again the probability of reaching B by v2n tends to one.
4. **Macroscopic growth:** for d≥B and l∈[v2n,v3n], K0d/l is bounded below away from zero; hence h_l(d)≥c_3>0 uniformly. Binomial domination across this fixed macroscopic interval gives D_{floor(v3n)}≥c_4 n with probability tending to one for some c_4>0. Descendant count cannot decrease. At birth j_n the lower bound then tends to one because K0→∞ and d/l≥c_4. This proves the claimed lower limit.

The comparison is only over independent birth randomness conditional on the past; the proof uses neither independence among potential descendants nor a postulated spatial distance. Natural labels are used as the construction coordinate for a probability estimate; chain fractions are invariant under relabeling. At the threshold u/v=q no pointwise limit is claimed, and that boundary has zero measure in the continuum integral.

## Consequence for invariant order statistics

Define the deterministic comparison relation i≺_q j when i<q j in the given natural labeling. The expected fraction of pair discrepancies with the actual transitive closure tends to zero: sample a uniformly ordered pair via discretizing two independent uniforms and apply the pointwise macro-gap convergence away from u=0,v=0,u/v=q, followed by bounded convergence (conditioning distinct labels changes probability by O(1/n)). Markov's inequality gives convergence of the normalized mismatch count in probability. Any r-element subset whose chain status differs must contain a pair discrepancy. Its fraction is bounded by binom(r,2) times the pair mismatch fraction. Thus all fixed chain fractions converge to the deterministic comparison-chain fractions.

For ordered normalized labels 0<x_1<...<x_r<1, chain status is equivalent to x_i<q x_{i+1} for each i. Substitute x_i=q^{r-i} y_i. The domain becomes the usual ordered simplex 0<y_1<...<y_r<1, and its volume relative to that simplex is the Jacobian q^{r(r−1)/2}. The formula for chain fractions follows. The reference permutation diamond has chain fraction expectation 1/r! (the relative order of r independent second-null-coordinate ranks); variance vanishes because pairs of disjoint sampled r-tuples of continuous iid points are independent and overlap contributes O(1/n). Thus fitting r=2 imposes q=.5 and fails r=3 asymptotically. At γ=.7 the candidate limit is pair .496585 and triple .122456, consistent with the earlier held-out finite CSG results but obtained without fitting additional data.

## Scope and next decision

This argument applies to the fixed Gaussian-type coupling sequence only. It supports excluding an entire one-parameter family as an asymptotic surrogate for these simultaneous 1+1 diamond order invariants. It says nothing about local finite suborders under different conditioning, couplings outside this family, quantum measures, physical time or full Lorentz covariance. The constant positive γ is essential; changing it with final target size changes the process and requires a separate protocol. Independent audit accepted the ratio tails, conditional geometric comparisons, stopped martingale variance and drift, final binomial domination, mismatch convergence, and simplex integration. Minor indexing precision was incorporated. This remains a conditional derivation, with no established novelty or empirical claim. No numerical uncertainties in the asymptotic argument; finite-size computation is in the parent report.
