# MIDDLEGROUND — jointly dynamical relations, matter and a projected common cone
2026-12-18 · exploratory mathematical and synthetic controls · follows [STO PR #36](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/36)

**Decision:** maintain the question of a common generative dynamics, but do not claim a fundamental scale or Lorentz derivation. A joint graph/spin equilibrium produces genuine bidirectional feedback; its exact reversible dynamical lift is positive and has a tunable configuration-space gap. Neither produces an observed physical scale. In a separate stipulated continuum, a protected degenerate low-energy subspace can have a common limiting velocity even when microscopic field velocities differ. Symmetry of that subspace, its mass matrix and the kinetic tensor remain inputs. A known z=2 versus z=1 control demonstrates why criticality alone is not enough.

[Joint protocol](joint-dynamics-protocol.md) · [Projected cone protocol](projected-cone-protocol.md) · [Topology feedback protocol](matter-topology-protocol.md). Each committed before its corresponding calculations (15fdf59, 144b386, 6a0d1ee). Six JSON artifacts replay byte-identically in the same execution environment. Six new regression tests. No empirical evidence, postulate/claim promotion or HRCM release change. Graph edge count, labeling measure, local update choice, model couplings, attempt rate and field content are imposed; physical units not calibrated.

## 1. Exact graph/spin feedback
[Results](joint-equilibrium-results.json) · [Code](joint_dynamics.py).

For a connected simple graph G, F=(U-M-6T)/choose(k,2) (previous protocol), k=2m/n, and s_i=±1,
 
    π(G,s) ∝ exp(b F(G)+K Σ_{ij∈E(G)} s_i s_j).
 
At fixed n,m the normalization is well defined. K affects the conditional spin distribution; the graph marginal is exp(b F) Z_spin(G,K), so matter modifies the effective graph potential. This is a joint equilibrium, not yet a physical matter Hamiltonian. For noninteger k in the separate N=5 dynamic fixture the normalization is extended algebraically to k(k−1)/2; this explicit implementation choice does not modify the N=6 protocol. For N=6, m=6,9,12, use all 3660,4945,455 connected labeled graphs and all 64 spin states: 579,840 graph-spin states, 15 parameter combinations per density, 8,697,600 weighted evaluations. K=0 factorizes; global spin reversal holds. Even-subgraph identity checked on two graph controls per m and all five K, maximum relative error 1.63e-14.

| m | b | K | mean Q | mean graph distance | mean M² | KL(graph vs K=0) |
|---:|---:|---:|---:|---:|---:|---:|
|6|.25|-1|.402868|1.839155|.045924|.035509|
|6|.25|0|.303523|1.837513|.166667|0|
|6|.25|1|.295651|1.838557|.792138|.000638|
|9|.25|-1|-.544558|1.411709|.036223|.181120|
|9|.25|0|-.573209|1.415083|.166667|0|
|9|.25|1|-.579319|1.415737|.964775|.000770|
|12|.25|-1|-1.718241|1.2|.026470|.041745|
|12|.25|0|-1.717614|1.2|.166667|0|
|12|.25|1|-1.718236|1.2|.996914|.000006|

Antiferromagnetic coupling at low density improves local Q about 32.7%, but mean distance is essentially unchanged. Its frustration penalizes triangles; it does not select extended geometry. Dense m=12 graphs all have diameter <=2 in this fixture. Negative microscopic coupling is not a negative temperature interpretation; K is simply a signed effective spin interaction. Tiny negative numerical KL values at K=0 are roundoff. No finite-size phase transition identified.

**Analytic separation.** Expanding each edge Boltzmann factor gives the standard even-subgraph relation
 
    Z_spin(G,K)=2^n cosh(K)^m Σ_{A⊆E: all deg_A even} tanh(K)^|A|.
 
Spin summation kills terms with odd parity at a vertex. For a tree only the empty subgraph survives; at equal n,m all tree topologies have identical spin trace for every K. On bipartite graphs parity transformation of spins on one side maps K to -K. At fixed n,m and connected G, ferromagnetic K→+∞ gives Z_spin/(2 exp(Km))→1 (two aligned ground configurations). At strong negative K unfrustrated bipartite graphs achieve the same ground energy, while frustrated graphs are exponentially disfavored; bipartiteness still does not select extended dimension. Feedback is therefore principally sensitive to cycles, frustration and intermediate ordering, not a general geometry selector. Context: [Chelkak, Cimasoni, Kassel, Ising combinatorics](https://arxiv.org/abs/1507.08242).

## 2. Equal-degree graph families: feedback can select an unwanted bottleneck
[Results](matter-topology-results.json) · [Code](matter_topology.py). 17 fixtures (n=12,16,20, degree4) and 5,722,112 exact spin configurations across fixtures. Histograms evaluated for seven K each. No graph entropy weighting, just fixed graph comparison. Bipartite spin trace even in K; Q4 and C4×C4 are isomorphic and yield exact identical histograms. All traces agree at K=0. At n=16, log Z minus the common n log2 + m log cosh(K) contribution:

| Graph | Q | Mean distance | Laplacian λ1 | K=.5 | K=1 |
|---|---:|---:|---:|---:|---:|
| circulant ±1,±2 |-.333|2.400|.738|2.32787|7.72793|
| circulant ±1,±3 |-.167|2.133|1.387|2.18419|7.72739|
| torus C4×C4 / Q4 |1|2.133|2|2.17135|7.72738|
| random bipartite 21 |.250|2.000|1.609|2.17301|7.72738|
| random bipartite 22 |.438|2.033|1.554|2.17278|7.72738|
| joined K4,4 pair |-.875|2.333|.354|2.36386|7.74692|

Matter-only trace at K=.5 or 1 favors the joined dense clusters among these 16-vertex examples. At negative K the same pair is favored among tested bipartite fixtures; at positive K=.5 the n=12,20 circulant ±1,±2 wins; neither criterion yields a universal spatial dimension. These examples show an unwanted route to large distance/small spectral gap: bottlenecks between compact clusters. Graph-gap reduction is not by itself evidence for an extended continuum phase.

## 3. Constructive positive quantum lift and non-identifiability of its gap
[Graph results](joint-graph-results.json) · [Joint results](joint-joint-results.json). Standard [Henley RK stochastic mapping](https://arxiv.org/abs/cond-mat/0311345), applied to previous bounded-support graph slide plus spin flips.

With normalized π and row stochastic P, detailed balance π_i P_ij=π_j P_ji. For q_ij local forward proposal, p_ij=min(q_ij, exp(logw_j-logw_i) q_ji), diagonal 1−Σ_{j≠i}p_ij. The operator H=I−D_π^(1/2) P D_π^(-1/2) has diagonal Σ p, off-diagonal −sqrt(p_ij p_ji), and H sqrt(π)=0. Its positivity follows exactly from
     
    ⟨v,Hv⟩=(1/2)Σ_{i,j}π_i P_ij |v_i/sqrt(π_i)−v_j/sqrt(π_j)|².

If the transition graph is connected, only multiples of sqrt(π) are in the kernel. A finite state gap is positive; the operator spectrum is bounded in [0,2]. One can form a formal unitary exp(−i H θ), but θ is dimensionless and no physical time conversion or locality in emergent physical space has been derived. H belongs to graph-configuration Hilbert space, not a Laplacian on physical space.

21 sparse diagonalizations (12 graph-only and 9 joint) passed connectedness, eigenvalue/residual and symmetry checks. Joint N=5,m=6 has 205 connected graphs ×32 spin states =6560 states. Graph-only N=6: at m=12 gap decreases from .0465202 (b=0) to 3.88566e-6 (b=2), ~12,000-fold; this may signal slow transitions between favored graphs, not an actual relativistic rest mass or critical scale. Max eigen residual recorded <3.3e-12.

| K | r=.25 gap | r=.5 gap | r=.75 gap | mean F | M² |
|---:|---:|---:|---:|---:|---:|
|-.5|.01807827|.03594994|.03302367|-1.949406|.078040|
|0|.01883118|.03766237|.05649355|-2.186378|.200000|
|.5|.01843179|.01956754|.01016242|-2.267565|.626123|

r is graph-proposal fraction; stationary π is identical for all r at fixed K. At K=0 H is a Kronecker sum and gap=min(r Δ_G,(1−r)2/n), verified independently by the regression test. Thus even a chosen joint equilibrium does not determine dynamic scale; kinetic weights must themselves be derived, measured or constrained by symmetry. At K=.5, r=.5/.75 the lowest excitation has 98.68%/99.40% of centered magnetization spectral weight, while at r=.25 the lowest reported modes have negligible overlap. Individual eigenvectors in degenerate subspaces are basis-dependent (reported spectral weights must not be interpreted as invariant mode identities; a full degenerate-projector sum would be invariant). No matter clock identified.

## 4. Criticality and dynamical class are independent gates
[Results](joint-controls-results.json). Known control: for 1D Ising equilibrium ξ=−1/log tanh K and Glauber mean mode λ(k)=1−tanh(2K) cos k. As K→∞, gap≈2 exp(−4K), ξ≈exp(2K)/2, hence gap≈1/(2ξ²), z=2. At the critical transverse-field Ising model h=1, epsilon(k)=4|sin(k/2)|; sampling k=2π/L yields z=1. These are different generators/ensembles; the latter spectral sample is not a claim about exact periodic finite chain ground-sector parity boundary conditions. Fit last three predeclared points: z=1.99972559 and .99998303. Both numerical gates pass. See [Glauber 1963](https://doi.org/10.1063/1.1703954), [Pfeuty 1970](https://doi.org/10.1016/0003-4916(70)90270-8). Locality, equilibrium, and criticality do not by themselves imply z=1.

## 5. Conditional common low-energy speed: mass locking
For two canonical fields let S=c1²+c2², d=(c1²−c2²)/2, a=S/2. Squared mode energies are

    λ±(k)=a k² + M² ± sqrt(M⁴ + d² k⁴).

For M>0, the lower gapless branch and upper gapped branch both have leading squared-energy slope a. The low branch is λ−=a k²−d² k⁴/(2M²)+O(k⁸). With unequal micro speeds c1,c2, at low k a common limiting coefficient can arise, but one branch is gapped; finite momentum dispersion violates Lorentz symmetry. M=0 gives the original two speeds. The apparent low-k common coefficient of the massive branch is not its front velocity; high momentum can still resolve the microscopic speeds. The model assumes a continuum, canonical time kinetic coefficient, a local mass mixing and a mass scale; none derives from the graph chain. All 12 parameter cases matched direct diagonalization.

## 6. Stronger constructive control: two protected gapless modes
[Results](projected-cone-results.json) · [Code](projected_cone.py).
General canonical quadratic operator M²+k²D, with projector P onto ker M² and positive mass gap on its complement. Degenerate perturbation theory gives leading low-energy squared-speed eigenvalues from PDP restricted to im P. In multiple dimensions the principal tensors must agree for every direction, not merely one. Multiple gapless modes share the low-energy speed iff this compressed gradient operator is c_*² times identity on the kernel (for canonical temporal kinetic term). For a nontrivial temporal tensor T, first whiten T and apply the same analysis to generalized eigenvalues. The result is a criterion, not a mechanism that automatically enforces it.

Take six fields in three identical copies A/B, microscopic D=diag(1,4,1,4,1,4); p=(1,1)/sqrt(2), P=(I3−J3/3)⊗pp^T, M²=μ²(I−P). P rank=2, positive mass gap on complement. Copy-permutation S3 acts on the surviving two-dimensional irreducible standard representation; its symmetric invariant projected operator is scalar. Direct compression gives 2.5 I2. Hence two independent gapless modes have identical limiting speed sqrt(2.5), while A/B microscopic speeds are 1 and 2. This is stronger than reducing all sectors to a single gapless mode. The degeneracy is protected by the imposed symmetry, not by arbitrary mass locking or equality of all microscopic velocities. At finite k symmetric low branches are still degenerate but not exactly linear.

Perturb one microscopic gradient value by ε. Projecting it adds a rank-one term with nonzero eigenvalue ε/3, since ||P e_1||²=1/3. Both original modes remain gapless, but squared-speed equality is lost.

| ε | limiting squared speeds |
|---:|---|
|0|2.5, 2.5|
|.01|2.5, 2.503333333|
|.1|2.5, 2.533333333|
|1|2.5, 2.833333333|

48 numerical eigenvalue cases (4 ε ×3 μ ×4 k) verified positivity, smallest-k slope convergence, basis invariance, analytic splitting and symmetric block diagonalization. Max symmetric analytic matrix eigenvalue error 7.71e-15, projector residual 4.71e-16. Distinguish exact degeneracy due to imposed group action from emergent Lorentz symmetry. A perturbation that preserves the representation symmetry preserves the scalar quadratic form; breaking it splits the velocities. S3 here is an illustrative internal symmetry, not a derived spatial or gauge symmetry. General interactions, relevant Lorentz-violating operators, radiative stability, isotropy and reconstruction of time have not been tested.

## 7. Next falsifiable path
1. Define a coherent joint graph + internal-state rule, including kinetic operators, not exclusively an equilibrium sampler. Seek a size-independent local specification (fixed density remains provisional). Compare non-RK perturbations and check positivity, reversibility/unitarity and reflection positivity where applicable.
2. On emergent extended geometry, measure physical-space correlations separately from configuration-space relaxation and bottleneck gap. Freeze N-dependent scaling, correlation lengths and competing geometry controls; reject compact cluster shortcuts.
3. Identify an actual low-energy degenerate subspace and symmetry from the microscopic rule. Measure projected kinetic and gradient tensors in at least two independent modes and all directions; deliberately break microscopic symmetry and test whether RG restores it. A common tensor for a single surviving mode cannot establish universal relativity.
4. Extract z independently for each gapless mode, positive spectral weights, dispersion and dimensionless ratio; test finite-size scaling before assigning physical units. Calibrate internal clocks independently of event index/gap, compare actual phases to proper-time null. No ageing identification or deviation from established Lorentz-invariant physics inferred.

OBJECTIVITY: invariant law, relabeling, positive evolution and observable quantities. MIDDLEGROUND: joint organizing dynamics, protected subspace and scale selection are candidates. RELATIVITY: common continuum cone and transformation symmetry remain a gate. All are distinct, not a demonstrated fundamental theory.

Reproduce: run joint_dynamics.py with equilibrium, graph, joint, controls separately; run matter_topology.py and projected_cone.py. Use single BLAS thread for reproducible numerical eigenvectors. Compare each stdout JSON to archived artifact; all six replays matched byte-for-byte in the current environment. Run test_joint_dynamics.py with existing repository pytest suite.
