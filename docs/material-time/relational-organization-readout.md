# MIDDLEGROUND — fundamental relational organization
2026-12-18 · exploratory, predeclared mathematical and synthetic controls · continuation of [fundamental scale and Lorentz emergence](fundamental-scale-readout.md)

## Executive decision

The most plausible research question is now **which relational dynamics can select the right large-scale geometry, generate a dimensionless scale, and support common Lorentzian matter propagation**, without choosing these outputs as inputs. This checkpoint improves locality and order consistency of a concrete graph rewrite, but does not find the full mechanism. Local square merit, cycle condensation and a dimension-neutral spectral-persistence score fail to uniquely select extended 4D geometry. In bounded annealing tests, none of 120 held-out geometry cells passes all frozen criteria (including neutral controls). Exact microscopic reversible locality and conservation of register information can give a dependency partial order, but not a physical time or a universal cone. Preserve all negative outcomes.

Seven protocols were committed before their calculations; each output has a byte-identical replay, including the global graph runs independently scheduled across processes. 180 graph trajectories, 4,838,400 proposed rewrites (including invalid proposals and controls), 38,710 exact labelled regular graph enumerations, 9,060 connected fixed-edge graph states checked for exact transition balance, and 24 reversible register schedules. No empirical finding, new accepted claim, change to O1–O6 or HRCM hypothesis/release.

## 1. Separation of fundamental inputs and derived structure

Let G be a finite unlabeled relational graph represented by arbitrary labels; a putative rule R acts on its state (possibly additional local degrees of freedom). Separate:
- state space and constraints (allowed local moves, conservation, positivity);
- stochastic sampling/quantum amplitudes and ordering (not an externally identified physical time);
- statistical phase, spectral geometry and dimension;
- scale from independent dimensionless ratio, then physical calibration;
- causal partial order, shared continuum principal tensor and Lorentzian unitary reconstruction;
- actual matter spectra, clock response and empirical evidence.

**Symmetry-breaking obstruction.** If R is deterministic and permutation equivariant, R(pi G)=pi R(G). For G invariant under every permutation, R(G)=pi R(G) for all pi. For a simple graph with a fixed set of vertices this implies empty or complete graph, since the permutation action is transitive on unordered vertex pairs. Inductively such a rule alone cannot pick nontrivial adjacency. Additional distinguishability, fluctuating local states, stochastic sampling, initial asymmetry or state-space extension is required. In a stochastic equivariant rule, the probability law can retain symmetry even if individual samples break it. This is not a no-go for emergent geometry; it specifies the missing mechanism. A relabeling-invariant objective likewise cannot uniquely name a specific vertex/axis.

**No physical time from bookkeeping.** Rewriting index, Markov sweep, heat-kernel diffusion parameter and measured proper time are different concepts. Detailed balance pi_i P_ij=pi_j P_ji at equilibrium means zero probability current; it does not create an intrinsic thermodynamic arrow. A low-entropy initial condition, record states and coarse-graining would have to be specified separately. Conservation of reversibly encoded information is not equivalent to conserved stress-energy, unitarity of a physical quantum theory or Lorentz invariance.

## 2. First concrete graph action and exact family limit

[Protocol R1–R3](relational-organization-protocol.md). For unordered vertex pair u,v let c_uv=|N(u)∩N(v)|, W=sum c_uv = sum_x choose(deg(x),2). Define U=sum c_uv for c_uv=2, M=sum c_uv for c_uv>=3, T=triangle count. Q=(U-M-6T)/W rewards a wedge with one alternative square completion; P=2*C4/W (C4=sum choose(c_uv,2)/2) rewards square count. Q<=1. No coordinate axes or target dimension in Q/P; fixed degree/mean degree is still an input. These illustrative scores are not an implementation of Quantum Graphity or combinatorial gravity. Those research precedents explore graph-locality and cycle/curvature-driven phase transitions; see [Konopka, Markopoulou, Severini 2008](https://arxiv.org/abs/0801.0861) and [Trugenberger 2017](https://doi.org/10.1007/JHEP09(2017)045). We do not claim to refute their full dynamics.

Analytic controls:
- Hypercube Q_d (binary words, edges single bit flips): each wedge completion unique, no triangle, Q=1; diameter d=log2 N. Maximal Q may correspond to compact logarithmic diameter and dimension d increasing with n, not a fixed extended dimension.
- D-axis cycle product with all lengths >=5: of choose(2D,2) wedges, D opposite pairs have no square and others unique; Q=(2D-2)/(2D-1). D=2,3,4 gives .6667,.8,.8571; compact-axis products have identical local score.
- Complete bipartite K_{k,k}, k>=3: every wedge ambiguous, no triangles, Q=-1; P=(k-1)/2. Pure square reward therefore favors excessive completion multiplicity.

The maximal local reward is not at an extended hypercubic torus even within these simple families. Q avoids the specific clique/biclique pathology of P but cannot by itself determine dimension, axis extent or metric.

## 3. Global edge-sampling exploration (R2)

Random simple connected graphs from a union of random perfect matchings (not claimed uniform regular ensemble), n=64,128,256, k=4,6,8, three seeds. Same initial states paired with fixed-degree symmetric 2-switch Q, degree-relaxed edge relocation Q, fixed-degree P, fixed-degree neutral swap. Symmetric proposals with valid-state rejection and connectivity veto; inverse probabilities equal for these particular global proposals. Five beta stages (0,.25,1,4,12), 12 attempts/edge/stage. The latter is a sampling schedule, not physical evolution; no uniform mixing/equilibrium assertion. Incremental counts independently recomputed from full adjacency at each stage. All final graphs connected/simple and correct fixed edge count.

At n=256, medians (each three seeds):
| k | model | Q | f_unique | f_ambiguous | degree CV | mean geodesic distance | ds(1), ds(3) |
|---:|---|---:|---:|---:|---:|---:|---|
|4|fixed Q|.365|.365|.000|.000|4.990|2.71,3.05|
|4|relaxed Q|.387|.387|.000|.474|4.802|1.98,2.53|
|4|fixed P|.148|.286|.122|.000|5.129|2.52,2.79|
|4|null|.007|.023|.000|.000|4.403|3.03,3.79|
|6|fixed Q|.345|.345|.001|.000|3.506|4.31,.99|
|6|relaxed Q|.353|.362|.003|.475|3.442|2.72,3.22|
|6|fixed P|.024|.232|.191|.000|3.653|3.79,1.69|
|6|null|.041|.075|.003|.000|3.328|4.62,.61|
|8|fixed Q|.324|.330|.004|.000|2.961|4.27,.03|
|8|relaxed Q|.331|.348|.011|.384|2.940|3.32,1.88|
|8|fixed P|-.018|.236|.201|.000|3.082|3.96,.17|
|8|null|.094|.152|.013|.000|2.898|4.32,.02|

Q reorganizes local motifs; P encourages ambiguous completions. No preregistered geometry pass (0/72 individual cells at n=128,256, 0/12 model-degree aggregate gates); lack of weak spectral plateau, Q threshold and/or distance trend. Increasing local Q is not enough. Relaxing degree does not spontaneously produce a regular substrate over these runs. This bounded negative result does not mathematically exclude long schedules or other actions, nor establish a thermodynamic phase diagram. Diffusion spectral estimators at very small graphs are finite-size dependent.

## 4. Corrected locality: no global connectivity veto

[Protocol L1–L4](relational-local-rewrite-protocol.md). R2 proposed switches of potentially distant edges; global connectivity veto is not a physically local operation. Exact 8-vertex counterexample: two disjoint supports each remove two cross bridges and add within-side edges. Both rewrites individually preserve connectedness, their combination disconnects. Veto outcome thus depends on order despite disjoint vertex supports. They algebraically commute absent global veto. Endpoints alone do not ensure acceptance independence since Q uses wedge neighborhoods.

A bounded-support rewrite eliminates that particular global problem. Choose oriented edge b-c and distinct path a-b-c-d. Replace a-b,c-d with a-c,b-d, retain b-c. Original path stays connected through a-c-b-d; removing/replacing these two edges therefore cannot globally disconnect G. Degrees and edge count preserved. The inverse uses reversed central edge c-b with same endpoints. Proposal probabilities (central oriented edge and uniform endpoint neighbors) coincide since degrees unchanged. At fixed k, denominator W constant; a score change involves only modified wedges/triangles in neighboring support. No global condition is needed except local simplicity (and verify after stages, not veto). This is a genuine bounded-support graph rewrite, although choice of local update, stochastic rates, degree and external beta are still specified.

18 paired instances (2 seeds per n,k), local Q vs neutral, same schedule. At n=256:
| k | local Q | neutral Q | mean distance Q/neutral | ds(1), ds(3), Q |
|---:|---:|---:|---:|---|
|4|.315|.010|4.837/4.412|2.78,3.27|
|6|.308|.038|3.465/3.333|4.38,.89|
|8|.314|.107|2.958/2.894|4.26,.03|

Every result maintained degree and connectivity; 0/24 individual held-out and 0/6 aggregate geometry passes, consistent with the earlier negative. No evidence that this constraint selects an extended dimension.

## 5. Degree-relaxing path-local rule

[Protocol D1–D2](relational-degree-protocol.md). Choose central oriented b-c, a in neighbors b excluding c. Replace a-b by a-c, leave b-c. Path a-b becomes a-c-b, preserves connectedness, simple graph and number of edges. Individual valences change, global mean density remains chosen. For such an elementary move q(reverse)/q(forward)=(deg_G(b)-1)/deg_G(c). Accept min(1,exp(beta DeltaF) ratio), F=(U-M-6T)/choose(k_initial,2); fixed normalization, no nonlocal denominator changes. This implements local Metropolis-Hastings conditional statistical dynamics, not physical time. At beta=0 still correct for unequal availability of forward/reverse choices.

18 paired instances same grid, local slide Q vs MH neutral; n=256 medians:
| k | action Q | neutral Q | degree CV Q/null | max degree Q/null | ds(1),ds(3) Q |
|---:|---:|---:|---|---|---|
|4|.323|.035|.751/.462|17/10|1.82,2.90|
|6|.373|.069|.656/.387|19/13|2.15,3.26|
|8|.374|.117|.520/.331|17.5/17|2.90,3.00|

Relaxed valency increased degree heterogeneity with this fixed-normalization rule in the bounded runs; no selection of regularity. At k=8 ds(1),ds(3) appear close, but local Q below gate and spectral dimension falls to .05 at t=10; not extended scale invariance. 0/24 individual and 0/6 aggregate gate. This is a further correction not tuned after seeing a successful geometry.

## 6. Exact ensemble and detailed balance — separate optimization from objective

[X1–X3](relational-exact-protocol.md). Enumerated all labelled simple degree-3 and degree-4 graphs on 8 vertices with independent recursive degree completions. 19,355 each (38,710 total), complements agree exactly as sets. Connected 19,320 and 19,355. At k=3 both objectives maximize at cube class (840 labelled graphs; 8!/48 possible labels for hypercube; verified analytical cube score and count), diameter 3. k=4 maximal Q=0 (840 graphs) at diameter 2; maximal P=1.5 (35 labelled graphs, all K4,4 by analytic score and 8 choose 4 /2 count). At beta=12 the exact P ensemble k=4 puts probability 1 to numerical precision on these compact configurations. Q at k=3 almost certainly chooses the cube class. This controls objective rather than convergence on n=8; no finite-system evidence of a true phase transition.

[M1–M3](relational-mh-protocol.md). Independently built the exact local-slide proposal matrix by elementary moves on all labelled connected six-vertex graphs of edge counts 6,9,12. Number of states 3660,4945,455 (9060 total). All proposal state graphs connected in these finite cases, all reverse/forward probability ratios exactly agree with D1. No global irreducibility theorem follows. For beta 0,.25,1,4,12, maximum balance and stationarity residual near machine precision (<=1.4e-18), max row residual 5.56e-16; tiny negative diagonal -2.22e-16 is roundoff, inside tolerance, not negative probability in exact theory. Equilibrium for k_mean 2,3,4 at beta=12 has degree CV .383683,4.60e-8,~0; Q .514550,~0,-1. For n=6 and k=3,4 high beta may produce regular compact states (distance 1.4,1.2), unlike larger finite annealing trajectory heterogeneity. Not a contradiction: exact small n and short larger annealing are different regimes. Stationarity and reversibility do not select a thermodynamic time arrow. True ensemble geometry, finite size scaling and physical locality remain to establish.

## 7. A dimension-neutral alternative: global scale persistence

[Protocol S1–S3](relational-multiscale-protocol.md). A global spectral plateau diagnostic has no fixed target dimension. Use normalized Laplacian L/k, product heat trace, t in log grid. Score longest interval of spectral dimension ds>=.8, |d ln ds/d ln t|<=.15, return probability>=10/N. Require at least two octaves. Not a microscopic local action and comparison at fixed N across degrees not a complete graph ensemble.

At N=2^20:
| Graph | longest persistence (octaves) | median spectral dimension |
|---|---:|---:|
| extended 1D cycle | 23.125 (upper scan edge) | 1.00002 |
| extended 2D cycle product | 12.125 | 2.00205 |
| extended 3D | 6.500 | 3.02151 |
| extended 4D | 3.750 | 4.08062 |
| 4-axis product, compact to 1 extended | 7.625 | 1.00056 |
| compact to 2 | 3.375 | 2.00638 |
| compact to 3 | 2.125 | 3.01963 |
| binary hypercube (20 axes) | .250 | 11.11963 |

At N=2^12 and 2^16 the 1D cycle also ranks highest. At equal N, lower-dimensional axes have greater extent and persistence; criterion rewards extendedness and rejects compact hypercubes but does NOT prefer four long axes. Even a plateau near 4 can indicate finite-size/crossover regime. This does not overturn exact cospectral graph counterexample of prior checkpoint. Spectral shape is a useful diagnostic, not a causal or geometry-generation law.

## 8. Information and order: positive exact result, with a precise limit

[Protocol E1–E4](relational-events-protocol.md). Put binary registers on a supplied graph. Each event acts on two sites with CNOT or SWAP (both invertible). Edges in event DAG point from each endpoint's previous event to its current event. For any two incomparable events, the supports cannot share a register, since shared register events form a local ordered chain. They commute. Any two linear extensions of a finite poset are connected by adjacent swaps of incomparable elements (move first element of one extension left through incomparable predecessors, then induct). Therefore all linear extensions induce identical composite operator, without interpreting a chosen topological listing as physical time. The partial order itself still is an input of local event sampling; graph geometry is supplied.

24 schedules (ring 128, torus 8x16, random degree-4 graph, eight seeds each), 512 events each, CNOT and SWAP same schedules. Event masks for potential ancestry take union at every event; actual CNOT GF(2) support can cancel, SWAP merely moves single input ancestry. Every final operator, potential ancestry and register state agreed across two random linear extensions per schedule (48 exact checks); reversing each circuit restored identity (48 exact reverse checks). Potential ancestry bounds actual support; graph distance from any ancestral register to output <= causal depth as each event crosses at most one graph edge. Hamming weight on one-bit input may change but is not thermodynamic entropy; reversible gate preserves information by invertibility. 
After eight normalized sweeps:
| topology | comparable event pair fraction | mean potential input ancestry | mean actual CNOT support | mean actual SWAP support | CV local event counts |
|---|---:|---:|---:|---:|---:|
| ring | .043574 | 8.985 | 2.665 | 1 | .345 |
| torus | .119530 | 38.005 | 5.954 | 1 | .359 |
| random degree 4 | .159754 | 60.256 | 6.532 | 1 | .355 |

Topology matters even when torus and random graph have the same valency. Exact shared event order and information preservation are compatible with very different actual influence structure. The structural causal bound is not a measured common limiting speed. Local tick counts are unequal without additional clock rule, and count of events cannot identify biological age or proper time. Related but distinct literature: [Nahum, Vijay, Haah PRX 8, 021014 (2018)](https://doi.org/10.1103/PhysRevX.8.021014) studies true random-unitary operator spreading and front broadening; this model is classical reversible GF(2), not quantum OTOC.

## 9. Connection to scale and Lorentz research; next candidate

Previous [fundamental-scale-readout.md](fundamental-scale-readout.md) demonstrates a conditional O(N) gap, isotropic Euclidean reflection-positive Gaussian/large-N reconstruction, interaction network common-cone result and failures of graph selection. This turn supplies **two useful exact prerequisites** (bounded-support connected rewrites preserving relation count, and order-independent reversible local gates) but no phase with validated extended geometry. A common order is not Lorentzian causal structure; first demonstrate large-scale geometry, independent volume calibration and physical shared propagation. Do not apply a known O(N) saddle to an unverified emergent graph as if it were the universe, or call reversible Boolean register transport a quantum field or clock.

Next preregistered direction proposed (not executed):
1. Formulate joint graph+internal states with a **local dynamical amplitude**, not a score targeting 4D. Include the possibility that graph edges are dynamically created/removed or that total relation/vertex count is conserved and interpreted only relationally; current study does not derive mean valency. Choose one explicit finite state family and unitary/positive transfer construction. Quantify locality/support and confluence of independent transformations; test exact small states before any continuum claims.
2. Seek a genuine statistical critical region by scanning coupling, system size and independent starts, measuring correlation lengths, susceptibility, finite-size collapse, topology/diameter scaling, and shape-sensitive correlations. Preserve held-out expander, compact-axis, cospectral and block controls; test if geometry is selected without graph catalogue/degree implying dimension. Require actual scale separation and distinguish long-range dimensional selection from merely short-scale motifs.
3. Derive and independently verify common principal tensors for at least two interacting fields including actual internal transition readouts; test preferred-frame corrections, unitary/reflection positivity and RG flows across thresholds. Only then derive common Lorentzian cone with calibrated scale.
4. Compare to observed Lorentz constraints and existing proper-time null. If no extended geometry, no continuum or no universal propagation, record bounded negative result; no hypothesis promotion. 
We do not propose that microscopic physical time is the Monte Carlo index or that graph statistics demonstrate time travel/ageing exceptions.

## 10. Artifacts and replay

OPENBLAS_NUM_THREADS=1 python script > result; use replay_organization.py for ordered parallel R2 replay. **Seven** new numerical studies, all twice byte-identical; protocols frozen separately and hashed. Regression controls in tests/test_relational_organization.py. Prior ten scale studies unchanged.

| Study | Frozen protocol commit | Results SHA256 |
|---|---|---|
| graph dynamics R1–R3 | fe988def630833c7d246a384a0ae29b6053ba040 | 2c335275dcb29f60eb1860547be23707317933022f9f56d038c08d01c09e16cc |
| event order E1–E4 | fc1a619653ef1d9297560d3f288076311551e1ad | c1103fb99770b52b5f48ba857d150276e78a2c4a59c746d9f6358e9c10a15344 |
| scale persistence S1–S3 | 3cde5d8ae57e6b384e597b349ee69d98c33159e0 | b86e91fb5c031c621132a615886a875e9a049ac5fbd98024bd0457d981f4d37c |
| local switches L1–L4 | dce382f1b592d135ea0c6909b24a913f3fdb34c6 | 889ab669f9bde8a200ef5b3aa697e22c92dc8439aaaa3435140e0d783a354b8e |
| exact regular X1–X3 | 37c8810931cd12afdf1173b9130072363ab4c1ae | fc3fe9f99e263c2d87ca4f6b70d5d7d35db7097bd17449ee3932101868f5a9aa |
| local valency D1–D2 | 207dbde80fba0c5d933110e0f155e655f8758ab5 | 5d999b2055c02597bd252387e6ed6257198c00717bb7b53c24450e49b163d132 |
| exact MH balance M1–M3 | c69aefa240bc023d76a8254872737c7b07322b3f | c434e2533a4a998c8a51629af91ede675c58dd0a0649855955cba8a79cc730a3 |

Source scope only STO, Objectivity and knowledge issue HRCM #56; no mass or paradox data changes, no expanded lab scope. No experimental evidence or new accepted postulates.
