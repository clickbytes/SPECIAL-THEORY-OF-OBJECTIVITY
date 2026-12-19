# MIDDLEGROUND — entropy requirement for reversible preparation of geometry

2026-12-19 · DERIVED / CONDITIONAL. Companion to [hyperfinite-entropy-bound.md](hyperfinite-entropy-bound.md). Applies to the stated graph basis and unitary evolution, including time-dependent Hamiltonians. No claim that a physical universe starts in a thermal or maximally mixed state. The unitary/finite-reservoir argument was independently reviewed and accepted within scope on 2026-12-19 (MG03 worker); the repeated-reset and subunital-filter extensions were subsequently audited by the same reviewer.

## Setup

Let the Hilbert space of total graph and internal state have dimension D_n. Let P_n have rank r_n, containing all and only the states of the target geometric family as in the earlier counting argument. Define f_n=r_n/D_n, with f_n≤exp[−a n log n+O(n)] for any fixed (α,R)-decomposable k-regular family where a=k/2−1−α>0 (or take an arbitrarily small α for hyperfinite families). Assume 0<f_n<1; f_n=0 gives p=0, while f_n=1 is a vacuous target. For an arbitrary initial density matrix ρ_n, let ρ(t)=U(t)ρ_n U(t)† under any unitary U, and p(t)=Tr(P_nρ(t)). Units and physical clock are irrelevant to these algebraic statements.

### 1. Min-entropy bound

For any orthogonal projector of rank r, Tr(Pρ)≤r||ρ||∞. Unitary conjugation preserves eigenvalues, so for every t,

    p(t) ≤ min(1, r_n exp(−H_min(ρ_n)))
         = min(1, f_n exp(log D_n−H_min(ρ_n))).

Here H_min(ρ)=−log||ρ||∞. In particular any initial Gibbs state of an extensive Hamiltonian at fixed inverse temperature has log D−H_min≤β(E_max−E_min)=O(n). This implies an exponentially vanishing geometric occupation at all times, even for an arbitrary later unitary unrelated to the Hamiltonian that prepared the initial ensemble.

A tighter bound for a specified initial spectrum is the sum of its r_n largest eigenvalues (Ky Fan variational principle). The maximally mixed state has p(t)=f_n exactly, independent of all later dynamics. These bounds are on measurement probability of a geometric property, not on amplitude in a single graph basis vector.

### 2. Von Neumann entropy bound

Use the binary projective measurement {P,I−P} on ρ(t) and on the maximally mixed reference I/D. Monotonicity of quantum relative entropy under this measurement gives

    log D_n−S(ρ_n) = D_rel(ρ(t)||I/D_n)
       ≥ p log(p/f_n) + (1−p)log((1−p)/(1−f_n))
       ≥ p log(1/f_n)−log 2.

The second inequality follows by expanding the binary relative entropy and bounding binary entropy by log 2, while −(1−p)log(1−f_n)≥0. Consequently,

    p(t) ≤ min(1, (log D_n−S(ρ_n)+log 2)/log(1/f_n)).

This controls states even if a small number of atypically large eigenvalues make H_min weak. For any initial ensemble with entropy deficit O(n), geometric occupation is at most O(1/log n). A positive lower bound p≥c>0 requires entropy deficit ≥c a n log n−O(n). This necessary condition is invariant under physical dynamics and initial representation changes implemented unitarily.

### 3. Finite internal reservoir

Append an independent auxiliary system of dimension d_E≤exp(Cn), with arbitrary initial state σ_E, including a pure state. Initially the entropy deficit of the product is

    log(D_n d_E)−S(ρ_n⊗σ_E)
      = (log D_n−S(ρ_n))+(log d_E−S(σ_E)).

The rank fraction of P_n⊗I_E remains f_n. Apply the previous inequality to arbitrary joint unitaries, then discard the reservoir if desired. A finite number of extensive entropy reservoirs cannot prepare positive geometric occupation from an initial O(n)-deficit ensemble in the asymptotic regime. Repeated resets, an initially correlated or low-entropy global state, a nonunitary dynamics with entropy export, a superextensive reservoir or a different graph state space are outside this conclusion; their entropy/information budgets must be explicit.

### 4. Entropy export and conditional success

Suppose a preparation uses a sequence of fresh auxiliary systems A_j of dimensions d_j, in arbitrary initially independent states. In each step apply a unitary to system plus new auxiliary system, then discard the auxiliary system. For system input ρ_j and auxiliary input σ_j, global entropy is conserved under that unitary and subadditivity of the final joint state implies

    S(ρ_{j+1}) ≥ S(ρ_j)+S(σ_j)−log d_j ≥ S(ρ_j)−log d_j.

Iterating bounds the system entropy deficit by its initial deficit plus Σ_j log d_j. To reach p≥c, the previous relative-entropy inequality then requires

    Σ_j log d_j ≥ c log(1/f_n)−log 2−(log D_n−S(ρ_0)).

Thus initially high-entropy geometry requires a superextensive entropy-export capacity in this preparation model. If the initial min-entropy deficit is bounded, a stronger coefficient is available: ρ_j⊗σ_j≼||ρ_j||∞ I, and joint unitary plus auxiliary trace gives ||ρ_{j+1}||∞≤d_j||ρ_j||∞. Iterating and applying the projector bound requires Σ_j log d_j ≥ log(c/f_n)−(log D_n−H_min(ρ_0)) for p≥c. If every fresh ancilla has bounded dimension d>1, the count of such operations must grow as Ω(n log n); if at most O(n) operations are permitted per update round, Ω(log n) rounds are required. The latter is a statement about an imposed update-count resource, not proper time. Correlations with not-yet-used auxiliaries invalidate the product-state step and must be charged to a different resource model.

A complementary conditional filter illustrates the other cost. For a trace-nonincreasing *subunital* completely positive map Φ, e.g. a single successful Kraus contraction K with KK†≼I, the output on I/D is at most I/D. The joint probability of filter success and geometric outcome therefore obeys Tr(P Φ(I/D))≤f_n. If the probability of successful filtering is s>0, the conditional geometric probability p satisfies sp≤f_n. A fixed p≥c requires s≤f_n/c. The single projective filter Φ(X)=PXP realizes p=1 and s=f_n, so the bound is sharp. For arbitrary input ρ, positivity yields the corresponding sp≤r||ρ||∞ under a subunital map. An arbitrary resetting channel need not be subunital; entropy export rather than rare postselection can pay the cost. No implication about physical observers or the probability of our universe is drawn.

### 5. Same diagonal, different preparation

Let |u>=D_n^(-1/2) Σ_j|j> be the uniform coherent state over the graph/internal basis and let ρ_mix=I/D_n. They have identical diagonal measurement probabilities. The coherent state has zero entropy while the mixed state has entropy log D_n. A unitary can map |u> to a pure state inside a nonempty target subspace, whereas ρ_mix stays unchanged. This control is an unrestricted unitary existence statement; a local rule accomplishing it at meaningful time scales remains to be demonstrated. It clarifies why an initial pure coherent amplitude, rather than a probability measure alone, is a substantial independent physical assumption. A convex mixture ρ_η=(1−η)I/D+η|u><u| has exactly the same initial diagonal for all η and its target probability obeys p_η(t)=(1−η) f_n+η p_pure(t). The entropy bound above is complementary for general mixed states.

## Consequence for the research graph

MG06 must distinguish (a) equilibrium sampling, constrained by state-counting and energy width; (b) coherent ground-state selection, which only establishes the outcome of an ideal spectral projection; (c) real-time evolution from declared initial states, subject to entropy and controllability; and (d) open-system preparation with explicit entropy export. A low configuration-space gap does not choose the initial state or supply a physical clock. Independent constraints on the state space, initial coherence or information export are candidate mechanisms. The argument does not require that one particular mechanism is realized in nature.

## Sources and reproducibility

This argument uses established density-matrix spectral inequalities and quantum relative entropy monotonicity. For the latter, see [Lindblad, Completely positive maps and entropy inequalities](https://doi.org/10.1007/BF01609396) and [Uhlmann, Relative entropy and the Wigner–Yanase–Dyson–Lieb concavity in an interpolation theory](https://doi.org/10.1007/BF01609834). Exact statements used here are also derived for projective binary measurement by the standard quantum relative entropy data-processing inequality. Reproduce the algebra via eigenvalue preservation, the positive projector trace bound, binary entropy ≤log 2 and the graph counting result. No numerical data needed; scope remains conditional on basis, projector and state assumptions. Follow-up numerical experiment uses the same-diagonal controls.
