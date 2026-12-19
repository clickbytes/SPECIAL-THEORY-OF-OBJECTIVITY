# MIDDLEGROUND — a local irreversible drive changes cubic graph populations weakly

2026-12-19 · **COMPUTED / CONDITIONAL.** [Frozen protocol](driven-geometry-protocol.md), [implementation](driven_geometry.py), [complete results](driven-geometry-results.json). Source revision f958ecc3 and the current [cubic catalogue](coherent-size-results.json). The only new mechanism in this packet is a bounded local circulation bias on valid path switches of connected cubic graphs. It is an imposed nonreversible rule; no microscopic physical clock, bath, emergent manifold, physical entropy production or Lorentzian dynamics is derived.

## Decision

The locally driven model genuinely breaks detailed balance: the 32 nonzero-drive rows all have nonzero class-channel cycle affinity, and their elementary stationary entropy production is positive (occasionally tiny because high b concentrates the probability). The reversible controls have zero EPR within rounding. The geometry-distribution TV threshold of 0.001 is crossed in 20/32 driven rows. However, the changes are small in the measured geometry and decomposition diagnostics. This finite screen supports distinguishing stationary nonequilibrium mechanisms from equilibrium selection. It supplies no compelling evidence of extended geometry and does not close MG06.

## Method

For each n=8,10,12,14, use all connected cubic graph isomorphism classes with exact multiplicities from the previous complete catalogue. Enumerate oriented path a-b-c-d and its legal switch to a-c-b-d, one-half weight per orientation. The outer path neighbors and the central b-c edge guarantee bounded support and preserve graph connectivity. For the union of path vertices and neighbors S, |S|≤10. The antisymmetric drive on each reversible elementary channel is

    d = (T_old C_new − T_new C_old)/150
    r = 0.5 min(1, exp[b(F_new−F_old)]) exp(γ d).

Here T,C count triangles and length-four unoriented cycles of the induced subgraph on S. Bounds T≤10,C≤15 imply |d|≤1; multiplying by the fixed γ=−1,0,+1 is conservative. Actual maximum absolute drive numerators are 12,16,10,10 for the four sizes. We retain all oriented channel multiplicities including distinct channels to the same target graph class. Deterministic vertex relabeling, reverse support, reverse channel multiplicities, row degrees, and the cubic catalogue counts pass exact checks.

The full generator is equivariant under vertex relabeling. Since the chain is finite, connected and has positive rates on reversible moves, the stationary distribution is unique and constant inside each isomorphism class. If p_i is stationary class mass and m_i the class multiplicity, the probability of each labeled graph in the class is p_i/m_i. For a channel with drive numerator d_num, target j and oriented channel count a_ij,d per graph, aggregate stationary class-channel flux is p_i a_ij,d r (where r is its single-orientation rate). Reverse multiplicity equality m_i a_ij,d = m_j a_ji,−d ensures that the log ratio of these aggregate fluxes equals the log ratio of the individual labelled forward and reverse fluxes. Thus summing over class/channel pairs gives **exact elementary-labelled EPR** without simulating every labelled graph. Coarse class EPR sums over distinct i≠j after aggregating channels; intra-class transitions are hidden. The log-sum inequality gives coarse EPR ≤ elementary-labelled EPR, verified in every computed row. EPR is in natural-log units per unit model update rate, and is not calibrated to physical entropy or time.

The master equation pQ=0 is solved using a reversible-reference diagonal change of variable p_i=π_i f_i, π_i proportional to m_i exp(bF_i). This preserves relative conditioning for exponentially small stationary weights; the normalized solution is checked against the original generator. For n=6 there is an independent full-label direct stationary solve (70 states) with explicitly enumerated channels. It agrees with the class solve and elementary EPR within the prescribed tolerances. The n=6 case is itself a negative control for nonreversibility: class 0 has 24 within-class oriented channels of drive numerator 0 and 12 channels to class 1 of numerator +18; class 1 has 72 channels back of numerator −18. The drive is exactly the gradient of a two-valued class potential, hence all actual labelled-cycle affinities vanish. The Gibbs exponent is merely shifted by 2γ·18/150 on class 1. Numerically the maximum actual full-labelled affinity is 2.22e-16 and EPR 6.69e-20 (rounding), so the imposed formula does not guarantee nonequilibrium for every accessible size.

The decomposition diagnostic is exact: partition vertices into connected blocks of maximum size R, maximizing retained internal edges via subset dynamic programming. Every feasible cut leaves such blocks, and deleting all inter-block edges realizes the same objective. The output is number of edges cut divided by n. R=2,4 are fixed; the small finite-size profile is only a potential input to a later hyperfiniteness study.

## Results

The complete labelled basis counts are 19,320; 11,166,120; 11,543,439,600; 19,491,385,914,000, represented by 5,19,85,509 classes respectively. All 48 (b,γ) rows completed. The table gives maximum TV from γ=0 across the two signs at each predeclared b. For the absolute magnitudes and signs of all geometry changes, see the results JSON.

| n | b=0 | b=.25 | b=1 | b=4 |
|---:|---:|---:|---:|---:|
| 8 | .019430 | .023440 | .000120 | <1e-6 |
| 10 | .013687 | .011089 | .000944 | <1e-6 |
| 12 | .011274 | .008511 | .001977 | <1e-6 |
| 14 | .009901 | .007885 | .003188 | .000003 |

At b=0 and b=.25 the largest TV falls across this size sequence; at b=1 it increases, although remains small. This is finite-size sensitivity of a fixed conservative drive; extrapolating any limit from four tiny sizes would be unjustified. High b suppresses probability shifts and stationary EPR despite nonzero cycle affinity; the microscopic departure from detailed balance remains and the fixed affinity condition does not imply a large steady current.

Across all 32 driven rows, the largest changes in absolute stationary means relative to matched γ=0 were:

| Observable | Max absolute change | Parameters attaining it |
|---|---:|---|
| Mean graph distance | .002059 | n=8,b=0,γ=-1 |
| Diameter | .014533 | n=8,b=0,γ=+1 |
| Minimum edge conductance | .001595 | n=8,b=0,γ=-1 |
| Motif F | .196558 | n=8,b=.25,γ=-1 |
| Decomposition R=2 cut/n | <2e-15 | all classes share cut/n=1 |
| Decomposition R=4 cut/n | .002392 | n=8,b=0,γ=-1 |

Elementary EPR ranges from approximately 8.24e-18 to .0044405; the maximum coarse EPR is .0042545. The largest hidden elementary-minus-coarse EPR is .0009754 at n=10,b=0,γ=+1. The nonzero elementary class-channel affinities are also visible in the ordinary class generator. Its maximum spanning-tree cycle affinity (absolute) is 0.106667, 0.066667, 0.113333, 0.113333 for n=8,10,12,14 respectively, for either nonzero γ. A stored cycle consists of the path from the tree root to its source, the non-tree edge, and the reverse tree path from its target. The class-channel cycle may represent a lifted labelled walk repeated under a permutation; elementary-labelled EPR is checked directly by multiplicity weighting. The irreversible drive can therefore produce circulating probability currents even when the change in class populations is small. Neither positive current nor entropy production is sufficient to identify a physical causal structure or select a dimension.

## Reproduction and limits

The mathematical mechanism is distinct from the coherent evolution experiment and from the Gibbs/RK finite-temperature entropy bound. The entropy theorem excludes certain extensive-energy Gibbs mechanisms in its stipulated full-trace setting, whereas the present imposed local-drive stationary measure need not be Gibbs. This finite experiment does not show whether any nonequilibrium mechanism can overcome the asymptotic geometry entropy cost. No large-n outcome or physical time is inferred. A future alternative must specify an independently motivated drive, include scaling and entropy controls, and compare complete ensembles while retaining the negative geometry evidence.

Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3. Single BLAS thread. All original frozen tolerances passed; a final run included additional explicit coarse-cycle and full-labelled n=6 cycle witnesses, with parameters and thresholds unchanged. The final run took 116.379 s and all fields shared with the first 114 s run agree exactly. Maximum absolute stationarity residual 8.86e-15, relative stationarity 7.24e-15, full-label n=6 probability error 1.00e-15 and elementary EPR cross-check error 6.69e-20. The reversible maximum elementary EPR over the four target sizes is 2.07e-28.

From `docs/material-time/`:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  timeout 485s python driven_geometry.py --budget 480 > /tmp/driven-geometry-results.json
```

- Protocol SHA-256 `7942ef04bc49f9b11869c3d683fecc84549a89ffb9655b5ac62c1cbcac452bf1`
- Code SHA-256 `cd1d4c573710a1f298180602d13c9893030755dbb1b98dda76da4927011186c3`
- Input catalogue SHA-256 `e3d1baecadb029b990fea8df6466d99231b277429272939caf7cd261a80e0e05`
- Results SHA-256 `0c0f9fa3bf38235ba9e9ff40a1f2b441f6923f3267bb002bd8ea2b2e8a74d42d`
