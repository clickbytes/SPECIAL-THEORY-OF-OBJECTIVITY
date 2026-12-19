# MG05 follow-up — exact graph-only coherent finite-size screen

2026-12-19 · COMPUTED in the frozen cubic graph-only family. [Protocol](coherent-size-protocol.md) · [Code](coherent_size.py) · [Machine-readable results](coherent-size-results.json). The companion [coherent-selection protocol](coherent-selection-protocol.md) supplies the actual kinetic operators and score. This is a finite geometry discrimination screen at n≤14, prior to MG06.

## Decision

Changing the coherent graph kinetic operator continues to alter the ground-state distribution markedly even when the labelled ensemble grows from 19,320 to approximately 19.5 trillion states. Nevertheless, the alternative distributions at every tested size and parameter have smaller mean pair distance than the uniform ensemble at the same n (apart from the exact uniform L control at b=0). The no-compensation rule A particularly weights classes with more allowed moves and higher conductance. At the largest size the distributions differ sharply from classical, with no qualifying unique most probable class change under the frozen criterion. These results establish sensitivity to kinetic choice, but give no positive evidence of an extended geometry phase or physical scale. Retain the graph-entropy obstacle and treat these coherent graph-only models as bounded negative geometry leads pending a genuine MG06 size-scaling test.

## 1. Exact class and multiplicity enumeration

The breadth-first graph search starts from a connected cubic cycle plus opposite-vertex matching. A move traverses only the degree-preserving local switch described in the parent protocol. On each graph, ordered equitable partition refinement splits vertices by neighbor counts to every cell, then individualizes vertices of the first nonsingleton cell in all possible branches. A complete traversal has a relabeling-equivariant tree. Each leaf induces a bijective labelling; two leaf paths give the same graph if their bijections differ by an automorphism. The set of paths producing the canonical minimum is transitive under the automorphism group, and this action is free because each complete labelling is bijective. Therefore counting those leaves gives the exact automorphism-group order. No floating-point spectrum is used for isomorphism detection. Every orbit size is n!/|Aut|. The resulting quotient incorporates labelled multiplicity instead of uniform weights over unlabeled classes.

| n | Reached classes | Published catalogue classes | Sum of labelled multiplicities | Measured wall seconds, first run |
|---:|---:|---:|---:|---:|
|8|5|5|19,320|0.136|
|10|19|19|11,166,120|1.168|
|12|85|85|11,543,439,600|9.110|
|14|509|509|19,491,385,914,000|96.542|

These counts match the independent enumeration in Brinkmann, Goedgebeur and McKay, [Generation of Cubic graphs (2011)](https://dmtcs.episciences.org/articles/551/download#page=4), Table 1 and Theorem 3.5 (targeted full-text sections read), also the [House of Graphs catalogue](https://houseofgraphs.org/Cubic). The catalogue's exhaustive counts establish that no class remains missing from the reached sets. As an additional post-calculation verification, every sum of labelled multiplicities matches the independently tabulated sequence [OEIS A004109](https://oeis.org/A004109), whose source references include Read's 1958 thesis and Robinson's 1976 enumeration. This labelled-count comparison was additional to the frozen criteria; it did not alter them.

For n=8, the complete parent labelled enumeration yields the same per-class multiplicities, geometric statistics and move degrees exactly after matching classes by canonical keys. All 16 class-probability vectors (classical and three models at each of four b values) agree to maximum absolute difference 6.66e−16. The graph code and eigensolver are shared with the parent controls, but the canonical class enumeration and multiplicity calculation are new implementations. No independent full-space diagonalization at n=10–14 is claimed. Quotient reachability plus strict positivity certifies a full-space ground state, while full labelled connectivity, full uniqueness and full spectral gaps are not established at these larger sizes.

## 2. Numerical and geometry controls

All switches preserve connected cubic graphs; exact integer orbit flux balance holds. Every representative's deterministic relabeling agrees on canonical adjacency, automorphism count and move degree. The 48 quantum ground-state solutions pass the frozen residual, Hermiticity, positivity and normalization thresholds. Maximum residual is 1.48e−13, maximum Hermiticity error 3.55e−15, maximum RK probability discrepancy 1.18e−12 and minimum returned amplitude 1.95e−17. Tiny tail amplitudes near numerical precision do not establish accurately resolved extreme-probability predictions. All L uniform controls at b=0 pass.

At b=0, compare classical uniform (which equals L and RK) with coherent A, the hopping operator without row-degree compensation. Distances are averaged over vertex pairs and then graph measurement probability; conductance is the minimum over smaller cut sides.

| n | Mean move degree uniform | Mean move degree A | Mean distance uniform | Mean distance A | Mean conductance uniform | Mean conductance A | TV A vs uniform |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|8|32.870|40.661|1.6429|1.6087|.3116|.3324|.3571|
|10|45.538|54.316|1.8889|1.8248|.2593|.3121|.4196|
|12|57.998|67.216|2.0921|2.0080|.2080|.2479|.4576|
|14|70.312|79.776|2.2711|2.1707|.1927|.2235|.4818|

The effect of removing row compensation persists and the total variation grows across these four sizes, accompanied by shorter distances and larger conductance than the uniform labelled ensemble. This is an empirical property of the specified finite family, compatible with preference for more switch opportunity. It does not show coherent criticality or macroscopic geometry.

## 3. Strong potential and distinct coherent distributions

At b=4, classical and RK probabilities concentrate on highest-score classes. The two coherent alternatives spread probability across more classes while favoring shorter paths than the classical concentration. Their TV distance from classical increases with n:

| n | Distance C/RK | Distance L | Distance A | TV L|TV A| Label entropy deficit C | Label entropy deficit L | Label entropy deficit A |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|8|1.7143|1.6205|1.6204|.7375|.6868|3.1347|.8484|1.2500|
|10|1.8889|1.8319|1.8210|.8293|.7896|3.4259|.6676|1.0865|
|12|2.1363|2.0262|2.0083|.9753|.9715|5.6645|.5661|1.0140|
|14|2.3844|2.2079|2.1798|.9939|.9942|8.0065|.4998|.9592|

These deficits are natural logarithmic units and equal log(total labelled graphs) minus Shannon entropy of measurement probabilities in the graph basis. They are distinct from thermodynamic entropy of the ground state. At n=14,b=4, class entropies for C, L, A are .7295, 5.4356, 5.0137 nats, respectively. Their full labelled deficits are computed accounting for exact automorphism multiplicities. At the same setting, mean diameter is 4.006 (C), 3.936 (L) and 3.857 (A), compared with a catalogue range 3–8. Mean conductance is .2218 (C), .2114 (L) and .2209 (A). The lowest-conductance class subset receives computed mass .0001147 in L and .000000222 in A; this is not reliable evidence of extended geometry. For all 16 b/n cells in C/RK and L/A, the record preserves full class probabilities, distance/diameter/conductance summaries, extremal subsets, score and move degree. No desired dimension enters the graph labels.

Under the frozen requirement that both classical and model top-class margins exceed 1e−6, L changes the top class in five cells and A in four cells (n=8: six changes across both rules; n=10: one, n=12: two; n=14: zero). At b=0 and n=10–14 many asymmetric graphs have the same maximum labelled multiplicity. For n=14 even at b=.25,1,4 there are tied classical maximal weights. The preregistered unique-top-class test is therefore inconclusive at n=14 despite very large TV differences. No thresholds were changed. Full-distribution comparison should remain the primary diagnostic, with the frozen discrete criterion reported unchanged.

## 4. Implications and limitations

The small-system kinetic alternatives do not select a fixed graph geometry by construction. The ensemble includes compact and relatively elongated classes, all connected cubic. The tested coherent ground state can be radically different from an RK equilibrium distribution. Yet fixed n≤14 remains far below a credible continuum scaling regime. Shorter paths and low mass on pronounced bottlenecks in this finite family do not prove absence of all finite-dimensional phases. Larger examples, including exact graph-only spectra with altered coupling or actual internal matter dynamics, would demand new protocols, adequate size gaps, competing controls, and independent physical observables. The underlying vertex count, degree, switch type and coupling grid are stipulated. There is no physical clock calibration, field propagation, Lorentz group, or emergent physical length in this screen.

The finite-temperature rank bound applies to the full labelled thermal trace under intensive O(n) operator norm. This graph-only ground-state study instead explores a particular zero-temperature limit. The entropy values above summarize graph measurements and cannot be substituted into that bound as if they were Gibbs entropies. The finite size sensitivity is COMPUTED and the fundamental geometry gate remains OPEN.

## 5. Reproduction and actual resource use

Run in the STO `docs/material-time/` directory:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python coherent_size.py > coherent-size-results.json
```

First run completed all requested sizes with total reported elapsed ~107 s, one BLAS thread, no random seeds. Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3, STO base `f958ecc3deb1ab7de682359d01733fb88bff01ce`. Parent source hashes at review time: `coherent_selection.py` e567b6b016a233aaeb768210e07a6a76cd91b0b1cbae3e853f0cef92fce304c7; `coherent-selection-results.json` 886467c792b94ea601533c1b365df7a3365be300d1ba1aad7052cbf03b1a1a04; `relational_exact.py` 1f81d89e99a399e51198c5c3dc0fd8fabbfd09f6490a0b970954b2336f6d5cf3.

Protocol frozen before implementation, SHA256 `a0361e150811b7e9e0c01a8a2708500a473699062974e6bab3bfc287cf475c39`. Script SHA256 `5432fae75bf9afd5e6cd1cd52661aeda5bdd09918b4af732348f526b6d6f1216`. Result SHA256 `e3d1baecadb029b990fea8df6466d99231b277429272939caf7cd261a80e0e05`. A second deterministic replay completed all sizes in approximately 110 s and matched the JSON byte-for-byte (`cmp` and matching SHA256). No native claim, thesis, dependency pin or release changed.
