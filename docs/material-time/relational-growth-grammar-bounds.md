# MIDDLEGROUND — growth schedule changes the geometric scaling law

2026-12-19 · DERIVED / CONDITIONAL, independently reviewed 2026-12-19 by the MG03 worker. Companion to [edge grammar experiment](relational-growth-grammar-protocol.md). Existing hierarchical lattice and random graph-substitution literature includes [Fractal dimensions for iterated graph systems](https://arxiv.org/abs/2212.01987) and [random-walk renormalisation on hierarchical lattices](https://doi.org/10.1088/0305-4470/18/17/023); abstracts checked. No priority claim. All lengths are graph edge counts and all resistances are unit-network quantities.

## Assumptions

Start with a connected finite graph with an edge between marked terminals. To simplify formulas use one initial edge. The fixed two-terminal gadget has E>1 unit edges, shortest terminal-to-terminal path length ℓ, effective resistance r>0, and terminal degrees one (bounded total degree in chosen examples). A synchronous generation replaces every edge once. An asynchronous step chooses one current edge uniformly and replaces it by the same gadget, retaining terminals and giving fresh vertices internal to the gadget. No additional inter-gadget edges. Terminal distance and electrical resistance are distinct observables. Let t be the asynchronous replacement count and M_t=1+(E−1)t the current total number of edges. Compare fixed edge counts, not arbitrary time units.

## 1. Synchronous scaling versus uniform asynchronous substitution

Synchronous terminal distance after g generations is ℓ^g exactly: each gadget connects to its environment solely via its terminals, so any old-to-old shortest route traverses a sequence of gadgets, each optimally costing ℓ edges. Terminal resistance is r^g by eliminating internal vertices into equivalent terminal resistors each generation. The global terminal-distance exponent relative to M=E^g is log ℓ/log E.

For asynchronous substitution fix a designated simple terminal path, initially the edge. Whenever one of its edges is replaced, consistently choose any shortest terminal route inside the new gadget; otherwise preserve the designated path. This path remains simple because the new internal vertices are fresh. Its length X_t evolves as

    X_{t+1}=X_t+(ℓ−1)ξ_t,
    Pr(ξ_t=1|history)=X_t/M_t.

Write a=ℓ−1, b=E−1. By conditional expectation,

    E[X_t]=Π_{s=0}^{t−1}(1+a/(1+bs))=Θ(t^{a/b})

with the standard log-product asymptotics from summing 1/(1+bs). For a=0, X_t=1 exactly. Actual graph distance between the marked terminals is at most X_t. Consequently for every ε>0,

    Pr(distance_t ≥ t^{a/b+ε}) ≤ C t^(−ε) →0.

For 1<ℓ<E, strict concavity of log on [1,E] gives log ℓ/log E>(ℓ−1)/(E−1). Uniform asynchronous growth therefore cannot have the same terminal-distance scaling exponent as synchronous growth (in probability) in this class. This excludes the matching-scaling hypothesis regardless of the finite simulation. It imposes no prohibition on an alternative extended geometry at a different exponent.

If the designated path is the unique terminal backbone (e.g. the dangling-triangle gadget consists of a two-edge terminal path with a cycle attached at a single branch vertex), graph distance equals X_t. For a>0, X_t→∞ almost surely: if the length stays at x for all steps after any finite time, the product of no-hit probabilities ∏(1−x/M_t) vanishes by harmonic divergence; induction over possible lengths gives unbounded monotone growth. Conditional drift of log X_t is

    E[Δlog X_t|history]=(X_t/M_t) log(1+a/X_t)=(a+o(1))/M_t

almost surely, whose sum divided by log t tends to a/b by weighted Cesàro convergence. Conditional variance of this increment is at most a²/(M_t X_t)≤a²/M_t, so the centered martingale has variance O(log t). Dividing by log t gives convergence to zero in probability by Chebyshev. Therefore log X_t/log t→a/b in probability for the designated path in any gadget, and this equals the actual distance exponent in the unique-backbone case. This process is a balanced triangular two-color Pólya urn with replacement increments (a,b−a) or (0,b), as in [Janson, Limit theorems for triangular urn schemes](https://doi.org/10.1007/s00440-005-0442-7); independent audit noted the established urn connection. For the dangling model E=6, ℓ=2, this exponent is 1/5; synchronous factor log2/log6≈.38685. For the path-only model E=ℓ=2 they both equal one. For the diamond model E=6, ℓ=4, the designated path bound is 3/5 versus synchronous log4/log6≈.77371. The shortest route can be shorter than the designated path, so equality at 3/5 is not inferred.

## 2. Asynchronous resistance growth

Replacing an edge e by a two-terminal unit-resistance gadget is electrically equivalent, for old vertices, to changing its resistance from 1 to r. Suppose r≥1. Use a grounded graph Laplacian L (positive definite since the graph is connected), unit terminal injection vector s, edge signed incidence column b_e (ground coordinate omitted) and old resistance R=sᵀL^(-1)s. Let I_e=b_eᵀL^(-1)s be the old current through the unit edge; the old edge-endpoint effective resistance r_e=b_eᵀL^(-1)b_e is at most 1 (the edge itself supplies a unit-resistance path). Write δ=(r−1)/r. After reducing the new gadget, its conductance is 1/r=1−δ, so grounded L'=L−δ b_e b_eᵀ. This network remains connected for finite r. Sherman–Morrison gives exactly

    R'−R = δ I_e²/(1−δ r_e).

Since 0<1−δ r_e≤1 and ≥1/r, the change lies between δ I_e² and (r−1) I_e². The unit-current energy identity Σ_e I_e²=R implies, averaging uniform choice over M_t edges,

    R_t(1+δ/M_t) ≤ E[R_{t+1}|G_t] ≤ R_t(1+(r−1)/M_t).

Iterating expectations yields lower/upper powers of t with exponents δ/(E−1) and (r−1)/(E−1). This is an expectation bound; the upper exponent also bounds growth in probability via Markov. It does not fix a typical lower exponent. For D (E=6,r=3), expected resistance grows between powers t^(2/15) and t^(2/5); the higher exponent .4 is still below the synchronous log3/log6≈.61315. For T (E=6,r=2), dangling subgraphs carry no current between terminals, so resistance equals the unique backbone length and its exponent is 1/5 in probability. For r=1, resistance is exactly unchanged. Models with r<1 need a separate inequality for increasing conductance and were not used.

## Implications

The rule selecting *which edge changes* is an independent piece of the model. The same replacement gadget, with all local degrees and terminal symmetries preserved, yields distinct geometric scaling under synchronized and uniform asynchronous updates. This weakens any inference of spatial dimension or physical clock exponents from a graph grammar alone. It also provides a constructive escape from the equilibrium entropy theorem, because accessible graphs are severely restricted by irreversible growth. A time-independent spacetime rule would need to explain that state-space restriction and update distribution, and decouple physical duration from the growth counter. Long-distance geometry, independent sectors and Lorentz emergence remain open.

Reproduce the argument by the conditional recurrence/product, simple martingale variance bound, electrical series-parallel elimination and rank-one matrix inverse identity. Numerical finite controls are in the parent experiment; no physical scale or absolute time calibration enters these formulas. The independent audit accepted the conditional recurrence, stopped-growth argument, logarithmic drift and variance, strict concavity comparisons, and rank-one resistance update. The results remain conditional, with no established novelty claim.
