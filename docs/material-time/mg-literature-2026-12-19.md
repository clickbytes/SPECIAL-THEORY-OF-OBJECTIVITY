# MIDDLEGROUND MG03 — graph entropy, coherent dynamics, and geometry selection

2026-12-19 · Focused prior-art review and conditional mathematical constraint. Source revision `f958ecc3deb1ab7de682359d01733fb88bff01ce`. Existing evidence: [relational organization](relational-organization-readout.md), [joint dynamics](joint-dynamics-readout.md), [joint protocol](joint-dynamics-protocol.md), [graph symmetry](graph-symmetry-readout.md). Status classifications below apply to this review, pending independent review; no empirical observation or native postulate change.

## Decision for MG04–06

**HYPOTHESIS:** a bounded-support coherent Hamiltonian, with independently specified off-diagonal graph/internal-state transitions, may discriminate extended geometry from the compact and bottleneck alternatives that defeated the prior local-action screen. The first experiment should measure both the equilibrium entropy cost and ground-state probability of geometrically classified ensembles. A fixed-lattice spectrum alone cannot distinguish geometry selection.

The previous STO results already demonstrate local graph moves and detailed balance, but 0/120 held-out geometry cells passed. Strong selection among a few hand-picked fixtures, or a gap in configuration space, is inadequate evidence for an extended phase. The most useful low-cost control is an entropy calculation, before another larger search over annealing parameters.

## 1. Conditional entropy obstruction for the STO regular subfamily

**DERIVED** (new application of established counting to the stipulated STO weights; no claim of novelty): Let k≥3 be fixed, Nk even, and let G range over all connected labeled simple k-regular graphs on N vertices. Define the existing local wedge score Q=(U−M−6T)/W, W=N C(k,2), and F=NQ. Each site has an Ising variable and the log Boltzmann weight is bF + K∑_(ij) s_i s_j, for intensive b,K independent of N.

Let A_N be a family comprising a_N isomorphism classes of regular graphs, with log a_N=o(N log N). Because U+M≤W and 3T≤W, -3≤Q≤1. Also |∑ s_i s_j|≤kN/2. Uniformly on the regular subspace,

```
C = 3|b| + k|K|/2
−CN ≤ b F + K Σ_(ij) s_i s_j ≤ CN
2^N exp(−CN) ≤ Z_spin(G) exp(bF) ≤ 2^N exp(CN).
```

The number R_N of connected labeled k-regular graphs satisfies log R_N=(k/2)N log N+O(N). This is obtained from the fixed-degree regular enumeration formula and asymptotically certain connectivity, applying Stirling's formula. Source: N. Wormald, *Models of Random Regular Graphs*, §2.2 Theorem 2.2 and §2.6 Theorem 2.10 (full text checked, definitions and formula), [PDF](https://users.monash.edu.au/~nwormald/papers/regsurveyfull.pdf).

The number of labeled representatives of A_N is at most a_N N!. Hence under the regular joint Gibbs ensemble,

```
P(A_N) ≤ min(1, a_N N! exp(2CN)/R_N)
log P(A_N) ≤ −(k/2−1) N log N + o(N log N) + O(N).
```

The same upper bound applies to the probability of this particular regular family within the larger connected fixed-edge joint STO ensemble, since its denominator includes every regular state while the numerator is unchanged. No uniform extensive bound on the action for irregular graphs is needed for that statement. It also applies to an RK ground-state measurement law if that law is the stipulated Gibbs distribution and its accessible component contains the counted states.

Consequences: fixed finite couplings cannot give positive asymptotic probability to a specified sequence of regular lattices or any family with sufficiently low isomorphism-class entropy under this labeled measure. Finite-state matter with bounded action per vertex or edge does not remove this obstruction. Allowing nonregular target families with bounded degrees admits a similar argument provided each target action is extensive and its isomorphism-class count obeys the same bound, but that is not required for this result.

Limitations: the counting is conditional on the specified measure and accessible state space. It does not exclude extended geometry when its allowed graphs themselves have superextensive entropy, non-Gibbs or off-RK coherent mechanisms, changed measure or restricted state space, or size-dependent coupling. A logarithmic-in-N coupling can potentially compete with this bound, but sufficiency and physical interpretation are unresolved. k=2 is excluded from the obstruction. The bound is asymptotic and can be numerically loose at available N. This is a mathematical result about occupation of a constrained graph family, not a continuum no-go theorem.

To reproduce, insert log N! from Stirling and log R_N from Wormald's two results in the displayed bound. There are no numerical data, random seeds or numerical uncertainty in this derivation; constants b,K and the definition of A_N are explicit, and the large-N remainder has not been made into a finite-N estimate. Next action is independent review and a finite-size screening comparison.

## 2. Relevant prior research and reading depth

| Source and read level | Existing result and implications for experimental design |
|---|---|
| Konopka, Markopoulou, Severini, [Quantum Graphity](https://arxiv.org/abs/0801.0861), abstract and introduction from v2 PDF | A graph Hamiltonian acts on connectivity states. Locality and dimension selection are proposed; the original paper gives low-energy evidence. The graph-based strategy is a precedent, not a distinguishing new hypothesis. |
| Konopka, [Statistical Mechanics of Graphity Models](https://arxiv.org/html/0805.2283), v2 full text sections III.2 eqs. 39–43, IV.1.1–3, V.2.1–3 | Graph counting yields size-dependent transitions; numerical experiments compare fixed inverse temperature with logarithmic scaling. Low-energy competitor chains of small subgraphs can dominate. Matter confinement can favor isotropic lattice families, using assumptions about particle states and length. For STO estimate graph multiplicities and matter factors separately instead of assuming a preferred box spectrum. |
| Wormald, [Models of Random Regular Graphs](https://users.monash.edu.au/~nwormald/papers/regsurveyfull.pdf), full text §§2.2, 2.6 (Theorems 2.2, 2.10) | Fixed regular degree and connectivity counting supply the entropy bound above. Explicitly state whether sampling is over labeled graphs, isomorphism classes, or another physical measure. |
| Henley, [From classical to quantum dynamics at Rokhsar–Kivelson points](https://arxiv.org/pdf/cond-mat/0311345), full text introduction, §3.4 eqs. 3.7–3.8, §4 | The detailed-balance similarity map inherits classical relaxation modes and equilibrium probability. The resulting operator cannot establish an independently determined coherent law. Compare off-RK kinetics with exact RK probabilities. |
| Loomis and Carlip, [Suppression of non-manifold-like sets in the causal set path integral](https://arxiv.org/html/1709.00064), §4 equations 4.3–4.13 (full text) | Oscillatory path sums for two-layer orders can be suppressed at suitable action parameters even when combinatorial multiplicity grows rapidly. The mechanism motivates amplitude-level controls, irrespective of whether the underlying state space is graphity or a poset. |
| Carlip, Carlip, Surya, [Path integral suppression of badly behaved causal sets](https://arxiv.org/html/2209.00327), v1 §§1–3 (full text excerpts), abstract | A path integral can suppress particular non-manifold-like causal order families. The causal order and dimension-specific action in the studied example are supplied. A test of the STO rule would need its own action and explicitly distinguish the input causal order from emergent geometry. |
| Roy, Juričić, Herbut, [Emergent Lorentz symmetry near fermionic quantum critical points in two and three dimensions](https://arxiv.org/html/1510.07650), §4.1 and conclusion, one-loop scope | Yukawa and gauge couplings produce infrared velocity attraction in specified field models. Compare independent mode velocities after perturbation rather than assume matching bare values. The dimensional setting and sector content are inputs of the reference. |

Additional useful reference leads, previously abstract-screened, remain queued: causal-set sequential growth (Rideout–Sorkin, [gr-qc/9904062](https://arxiv.org/abs/gr-qc/9904062)); equivariant direction selection constraints for Poisson sprinkling (Bombelli–Henson–Sorkin, [gr-qc/0605006](https://arxiv.org/abs/gr-qc/0605006)); CDT phase and diffusion studies ([1203.3591](https://arxiv.org/abs/1203.3591), [hep-th/0505113](https://arxiv.org/abs/hep-th/0505113)); GFT condensates ([1303.3576](https://arxiv.org/abs/1303.3576), [1602.08104](https://arxiv.org/abs/1602.08104)); radiative Lorentz naturalness ([gr-qc/0403053](https://arxiv.org/abs/gr-qc/0403053)) and coefficient bounds ([0801.0287](https://arxiv.org/abs/0801.0287)). Full LQG, spin-network, tensor-network, analogue gravity, dimensional transmutation, EFT, relational quantum mechanics and thermodynamic spacetime research remains OPEN. This focused packet does not complete the entire literature request.

## 3. Experiment discrimination and follow-up

1. Compare existing fixed-degree Q and graph-spin models against matched compactified axis, chain-of-clusters, rewired expander and cospectral controls. Include labels via multiplicity N!/|Aut G| for exactly enumerated classes. Separate the log weight of a representative from the total weight of graph families. Use exact spin trace on tractable graphs or a numerically controlled estimator. Report fixed intensive b,K and separately declared size-dependent choices. Freeze sizes, sampling, geometric classification and effect sizes before experiments. Any test restricted to hand-picked families is a screen; it cannot measure their true probability in the full ensemble.
2. Define graph/spin basis states and finite local Hermitian transitions. Use the existing RK operator as a baseline, independently perturb its diagonal and off-diagonal coefficients under the same accessibility and symmetry constraints, and check normalization, positivity where required and spectral residuals. Use expectation or full ground-state distributions of the same geometry observables across parameters. A change in eigenvalue gap alone fails this discriminator. A genuinely non-RK perturbation can change the relative weight of graph geometries; this is a hypothesis, not a predicted positive result. An irreducible transition component and nondegenerate ground state must be established or use the full ground-state projector with an explicit preparation assumption.
3. If quantum interference is introduced, distinguish Hermitian real-time evolution, Euclidean ground-state projection, and a Lorentzian path sum. Complex phases of histories do not themselves define Born probabilities over geometry classes. Preserve a positive-weight control and demonstrate that relevant interference survives an invariant relabeling prescription. Poset growth has causal order as an input and requires independently calibrated volume before a metric can be inferred.
4. Scale only after a finite experiment passes the matched controls. Test diameter/volume growth, spectral plateau, local degree/short-cycle structure, conductance bottlenecks and mode localization jointly. Report uncertainty and failure under held-out sizes without adjusting thresholds. Criticality and shared-sector Lorentz dispersion are separate later gates.

**OPEN:** whether generic extended graphs have sufficient entropy within a well-defined emergent geometry class, and whether a coherent rule with intensive local couplings can favor such a class. A finite counterexample or negative result must remain in the graph even if another model is chosen. No numerical experiment was performed in this packet; MG04 owns protocol formation and MG05 owns the subsequent calculation.
