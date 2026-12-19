# MIDDLEGROUND — entropy obstruction for uniformly decomposable geometries

2026-12-19 · DERIVED / CONDITIONAL. Extends the [MG03 regular-family entropy argument](mg-literature-2026-12-19.md) to a whole family of geometries rather than a fixed list of lattices. Independently reviewed within stated assumptions (MG01 worker, 2026-12-19). Source revision f958ecc3. No empirical claim or claim of originality.

## Assumptions

Let k≥3 and q≥1 be fixed integers. Along admissible n with kn even, the accessible graph basis contains all connected labelled simple k-regular graphs on n vertices. Each graph carries q^n internal basis states. The Hamiltonian H_n is Hermitian and has operator norm O(n) after a possible common scalar shift. The inverse temperature β≥0 is independent of n. The Gibbs ensemble is the full trace; a restriction to normalized permutation-invariant orbit states is addressed separately below. Let P_n be the orthogonal projector onto all internal states associated with an isomorphism-invariant graph property.

Call a graph (α,R)-decomposable if deleting at most floor(α n) edges produces components of at most R vertices. This is the finite-size event to be measured. A family is hyperfinite if such a decomposition exists for every α>0 with R depending on α but independent of n. Uniform subexponential upper bounds on ball growth imply this property, as do several familiar bounded-degree geometric families. These conditions are explicit and stronger than a measured spectral-dimension plateau or large diameter.

## Lemma: counting decomposable graphs

Fix α>0 and integer R. There are finitely many isomorphism types of connected simple graphs having at most R vertices; denote their number by t_R. A graph with all components of size ≤R is specified up to isomorphism by multiplicities of these types. Each multiplicity lies in [0,n], so at most (n+1)^t_R such disconnected graph types exist. Choose a deterministic labelled representative for each. Any graph in the decomposable family can be recovered, up to isomorphism, by inserting ≤floor(α n) edges among its n vertices. For M=n(n−1)/2, the number of such edge sets is at most

    sum_{j=0}^{floor(α n)} binom(M,j)
      ≤ (floor(α n)+1) (e M/floor(α n))^floor(α n)

for sufficiently large n with 1≤floor(α n)≤M/2. For α=0 the sum is one. The logarithm is α n log n + O_α(n). Hence the number U_n(α,R) of nonisomorphic (α,R)-decomposable graphs satisfies

    log U_n(α,R) ≤ α n log n + O_{α,R}(n).

There are at most n! labelled representatives per type. The bound is intentionally an overcount; connectivity and regularity restrictions only decrease the numerator. In particular any fixed hyperfinite family has log U_n=o(n log n) (for nonempty sizes), by choosing α arbitrarily small. The result uses a counting argument, not a numerically inferred property.

For uniform subexponential ball growth |B(v,r)|≤f(r), choose a fixed R_0 such that (1+α/k)^R_0>f(R_0). In any induced residual graph this same upper bound holds. Pick a vertex; some ball of radius r<R_0 has next-layer size ≤(α/k)|B(v,r)|, since otherwise exponential growth would contradict the upper bound. Cutting its boundary costs ≤α|B| edges and leaves a piece of size ≤max_{r≤R_0} f(r). Recurse on the remaining induced graph. Summing costs gives ≤α n deleted edges. (For α=0, use the hyperfinite definition with α>0.) Thus this geometric condition implies hyperfiniteness with explicit dependence on the uniform volume envelope.

## Theorem: finite-temperature suppression

By fixed-degree regular graph enumeration and asymptotically certain connectivity, the number R_k(n) of labelled connected k-regular graphs obeys

    log R_k(n) = (k/2)n log n + O_k(n).

Let d_n be the dimension of the full labelled joint basis. It is at least R_k(n) q^n. Let P_n project onto the (α,R)-decomposable graphs inside the k-regular sector. Its rank is at most n! U_n(α,R) q^n. The spectral order inequalities

    exp(-β||H_n||) I ≼ exp(-βH_n) ≼ exp(β||H_n||) I

hold for any Hermitian H_n, with no commutation assumption on P_n. Taking traces against P_n and the identity,

    Tr(P_n exp(-βH_n))/Tr(exp(-βH_n))
      ≤ exp(2β||H_n||) rank(P_n)/d_n.

Combining these inequalities gives

    log Pr[(α,R)-decomposable]
      ≤ −(k/2−1−α)n log n + O_{k,α,R}(n) + 2β||H_n||.

For fixed α<k/2−1, fixed R, and β||H_n||=O(n), the right side tends to −∞. This holds even with off-diagonal graph-changing coherent couplings. It also excludes asymptotic finite-temperature concentration in an entire fixed hyperfinite family, with limsup log Pr/(n log n) ≤ −(k/2−1) by the arbitrary-α argument. A familiar lattice family is only a special case. Near-geometry families admitting up to δ n individual edge toggles (symmetric difference after relabeling on the same vertex set) from a hyperfinite family are likewise suppressed for fixed δ<k/2−1. Remove the added edges and the decomposition cuts of the base graph: the remaining graph is a subgraph of its bounded components. The total cut is at most (α+δ)n. If edge counts agree, added edges number at most δn/2, giving the stronger threshold δ<k−2.

Permutation-invariant orbit subspace variant: if the Hamiltonian preserves the orbit subspace, and the Gibbs trace is taken only in that subspace with an orthonormal basis of simultaneous graph/internal-state orbit sums, its dimension is at least R_k(n)/n! (one all-equal internal-state orbit per graph type, assuming the group acts by permutation on the local basis). Its target projector rank is at most U_n(α,R) q^n. The same coefficient follows, because log q^n=O(n). This variant is a separate choice of physical ensemble. A uniform quotient measure cannot remove the leading entropy penalty by itself.

## Why it applies and where it stops

In the [coherent-selection protocol](coherent-selection-protocol.md), the weighted path-switch adjacency has row sum ≤n k(k−1)^2/2; spin flips add n. The edge Ising term and motif action are bounded O(n) at fixed k. The graph and spin kinetic adjacency norm is bounded by the maximum row sum for the full symmetric operator. Thus H_L, H_A and H_RK are extensive in this norm at fixed couplings. The finite-temperature bound applies to each, even though their ground-state distributions differ. The RK ground state also separately inherits the classical equilibrium argument when its measure is the prescribed Gibbs weight at fixed intensive b,K.

The theorem says nothing about a bare graph's actual physical temperature, real-time unitary evolution from a prepared state, a zero-temperature ground state, inverse temperature or coupling growing with size, dynamical restrictions that remove most graph states, variable degree, nonextensive interactions, nonuniform or nonpositive history amplitudes, or geometries outside the decomposability assumption. It gives a shift-independent necessary cost scale: with fixed α below threshold, maintaining probability bounded away from zero requires β(E_max−E_min) ≥ (k/2−1−α)n log n−O(n), using the optimal scalar shift in the norm inequality. It does not show that reaching this scale suffices. As a control, H=−ΔP with target rank r and full dimension d gives p=r exp(βΔ)/(d−r+r exp(βΔ)). For Δ=n the ground space is exactly the target but finite β still loses to the rank fraction; βΔ=log((d−r)/r) yields p=1/2. This artificial projector is nonlocal and only demonstrates the distinction between ground selection and finite-temperature entropy. Pure graph label removal has a different measure but does not by itself evade the asymptotic counting bound above.

This limits the previous idea that another intensive local equilibrium action alone might select robust extended geometry. For this class, MG06 should explicitly separate finite-temperature Gibbs/RK mechanisms from coherent ground-state and nonequilibrium mechanisms; it should not spend a new scan searching for a universal positive asymptotic result contradicted by these assumptions. Measure decomposition profiles alongside spectral dimension and volume growth. A failure of uniform hyperfiniteness does not establish a physically acceptable spacetime.

## Literature and evidence level

- N. Wormald, [Models of random regular graphs](https://users.monash.edu.au/~nwormald/papers/regsurveyfull.pdf), Theorems 2.2 and 2.10, as checked in MG03. Established regular graph enumeration and connectivity.
- G. Elek, [Parameter testing in bounded degree graphs of subexponential growth](https://arxiv.org/abs/0711.2800), v3 §1.3, full-text relevant section checked. Established hyperfinite classes and uniform growth implication. The elementary ball argument above separately reconstructs the needed inequality.
- K. Onak, [On the complexity of learning and testing hyperfinite graphs](https://onak.pl/download/publications/Onak-hyperfinite_complexity.pdf), §1, full-text relevant section checked. Hyperfinite examples and bounded-component reconstruction context.
- T. Konopka, [Statistical mechanics of graphity models](https://arxiv.org/abs/0805.2283), §§III–V, as checked in MG03. Previous graph entropy and size-dependent coupling obstruction; no priority claimed for its generalization here.

Reproduction: follow the component count, regular count, Stirling asymptotics and matrix spectral-order inequalities. No numerical uncertainties in the argument; asymptotic O constants are not estimated from data. This mathematical result is conditional, The independent audit checked the count, ball partition, noncommuting projector trace, orbit-space assumptions, edit-distance extension and spectral-width bound; the corrections above incorporate its scope clarifications.
