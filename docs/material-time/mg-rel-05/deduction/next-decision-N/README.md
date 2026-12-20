# N01 numerical admissibility and D01/D02 dynamics decisions

20 December 2026. **Development controls and retrospective evidence.**
The fixed small controls support the grounded inverse as an independent
gap reference. Frozen relaxation, heat probability radii and wave energy
need observable-specific checks before they can support physical transfer.
For one fixed lazy-walk observable, distance-stratified sampling markedly
reduces finite-population variance on six archived graph pairs.

[Prospective control design](PROTOCOL.md) was committed at
`e59dbcf872` before N01/D01 execution and extended for D02 at
`dcc7491173` before that calculation. The immutable input revision is
`aa0be4ccf9a2e67019d4bded891362b905517b30`. The two pools 51 and 52
were untouched. This scratch work uses no production worker or output path.

## N01 — Positive gap reference and failure controls

For incidence B define the symmetric normalized Laplacian
L = D^(-1/2) BB^T D^(-1/2). On a connected graph with positive degrees
its null direction z is sqrt(D) normalized to length one. Let P = I - zz^T.
Remove one row and column of L, solve the grounded system against the
non-anchor entries of Pb, insert zero at the anchor and apply P again.
In exact arithmetic the missing row follows from the null identity and
the last projection chooses the unique null-orthogonal solution. Thus
the implicit operator is L's Moore-Penrose inverse, whose largest
positive eigenvalues are reciprocals of the smallest positive L levels.
It never materializes the dense inverse. Sparse LU fill and conditioning
still constrain capacity. Agent A reviewed the mathematical identity,
generalized eigenvector normalization, complete cluster comparison and
index limitation before scoring.

[Admissibility matrix](numerics/admissibility.csv) and [full raw results](numerics/gap-results.json)
include 24 fixed fixtures. Twenty gaps passed both grounded solves with
different anchors, both ordinary negative shifts with different starts,
null alignment, original-L residual and available analytic/dense references.
K2 used an exact two-by-two check. Three results were withheld
(disconnected control, isolated vertex and a degree-preserving synthetic
g5 rewire that disconnected the graph). Root labels for synthetic fixtures
encode the first motif. Subsequent types are independent random bits.
Each fixture's seed namespace is 0x4e30314e and stream index separates
growth from rewiring. The single disconnected rewire is a retained
failure, illustrating the need to verify connectivity after an edit.

The maximum relative gap discrepancy was 6.76e-12. The two star fixtures
have gap multiplicities 30 and 126; the entire eigenspaces were compared
by singular values of their overlap with the normalized generalized
dense reference. Minimum singular value exceeded 0.99999999999999.
The analytic path, cycle, star and torus values agree within 1.46e-13
relative. Between solver implementations the agreement threshold is 1e-7.
The dense references were limited to at most 256 vertices, and the
exact Fraction inertia control to at most 32. Two-coordinate exact
congruence avoids division by a zero diagonal pivot and checks one
negative eigenvalue of a symmetric zero-diagonal off-diagonal pair.
Rational endpoint counts place the first strictly positive level between
the two proposed bracket endpoints for the small controls. For larger
fixtures multiple numerical methods do not establish rigorous eigenvalue
index bounds. No g8 reference, large rewire admission or solver release.

[Retained failure records](numerics/regression.json) reproduce:

| B0 g3 | Frozen reported gap | Independent grounded gap |
|---|---:|---:|
| Base | .00332832499976230 | .00161265931155478 |
| 10 | .00373207436508932 | .00164544155237007 |

The original E6 calls returned the third level and both missed the null,
despite small residuals. The corrected scratch shift and grounded inverse
agree with the original generalized dense reference. The frozen status
is insufficient to admit relaxation as a validated measurement.

| D patch threshold | Exact negative count | Original numerical count | v3 |
|---|---:|---:|---|
| .4226497308103741 | 1 | 2 | Held |
| 1.5773502691896257 | 4 | 5 | Held |

The exact arithmetic is independently implemented using Fraction
congruences in [admissibility.py](admissibility.py). The archived
[v3](../../runs/NEXT-96/hour1/C/reduction-audit/README.md)
guard abstains in both cases. Seven existing reduction regressions and six
new tests are part of the replay. Reproduce in a fresh process because
the original B0 eigensolver has an implicit start and can depend on call
order. Platform-specific near-pole behavior can also differ.

The local gap battery's cumulative fixture time and process high-water RSS
are in [timing.json](numerics/timing.json). This was a low-priority serial
control, with Python 3.13.5, NumPy 2.2.4 and SciPy 1.15.3, one BLAS thread
and a 3 GiB VM cap. It measures the entire combined battery. It provides
no estimate of the relative production throughput of the individual
solvers. That benchmark still requires matched workloads and a separate
resource receipt.

## D01 — Heat probability mass is distinct from squared field

The frozen [scaling.py](../../scaling.py) propagates the symmetric heat
field x = exp(-tL)e_s. Its conserved scalar is sqrt(d)^T x = sqrt(d_s).
The physical interpretation as a continuous-time random walk probability
at vertex i is p_i = sqrt(d_i) x_i / sqrt(d_s), a nonnegative vector
summing to one. The frozen `_radius_summary` squares the field before
forming coverage quantiles. Its radius and tail are legitimate squared
amplitude observables. The propagation metadata's `mass_quantiles`
label does not make these probability-mass quantiles.

The [24 small exact rows](numerics/fronts.csv) compare endpoint,
central and independently seeded sources on path17 and star32.
Twenty-one rows give different quantiles (50%, 90% or 99%) under the two
measures, with a maximum two-hop difference. For path17 at source 0
and t=1, probability radii are (1,2,3) while frozen squared-field radii
are (0,1,2). Exact dense heat and sparse heat agree to FP64 precision.
The old outputs contain ordinary sum, degree-weighted mass, L2 norm,
thresholds and radius summaries. The arrays themselves are transient in
the worker, so these aggregates cannot generally reconstruct probability
quantiles. Rerun a verified graph, its recorded source and probe times.

A minimal **proposed versioned correction** retains frozen records and
existing radius semantics under a clearly named squared-field metric.
Add a separate heat probability-radius and mass-tail calculation from
the degree-weighted field divided by its measured conserved mass, with a
nonnegativity tolerance and independently checked mass conservation.
Normalize the source probability before aggregation. Keep amplitude
threshold arrivals as a separate measurement, include the initial t=0
observation, and retain right-censoring. The exact path fixture is a
targeted regression in [test_admissibility.py](test_admissibility.py).
A frozen uniform source is vertex zero (first point of a linspace),
requiring independent seeded selection for a new uniform-cohort claim.
No frozen outputs were rewritten.

### Wave velocity

The frozen fixed-graph propagator pairs the field at time t with the
backward finite difference velocity centered at t-dt/2. For the
[48 exact source-time-step comparisons](numerics/fronts.json)
the maximum frozen energy errors are 0.08579 and 0.04331 at dt=1/8
and 1/16. The synchronized existing event-interval wave advance has
maximum energy errors 0.007627 and 0.001906, approximately fourfold
reduction. Its maximum velocity errors decline from .004710 to .001177.
Exact energy density sums to the global invariant to FP64 precision.
A versioned fixed-graph control should use synchronized velocity
(or explicitly label the discrete half-step invariant), check energy
density and radius accordingly and retain the original amplitude fields.
The frozen velocity/energy estimate should be withheld when an H7
interpretation requires simultaneous physical time. No claim follows for
event propagation on growing graphs.

Q should review these measurement semantics before dispatching the shared
probe queue for a versioned release. They do not invalidate independent
E5 return and ball measurements. Production is unchanged.

## D02 — Conditional variance of source-distance stratification

At a fixed tick n=8 of the lazy walk on an unchanged-degree paired graph,
the diagonal return difference is identically zero at common-edge
distance r>=4 from any edited edge endpoint. The existing
[closed-walk proof](../../runs/NEXT-96/hour1/Q/return-locality/PROTOCOL.md)
establishes this from the minimum altered closed path length 2r+1.

The [complete D02 data](numerics/stratified.json) use exact replayed
g6 archived A4r2 histories 1, 33 and 107, both roots. Degrees, graph and
birth hashes and distances to the edit set in both complete arms were
verified. Every vertex at r=0,1,2,3 was evaluated with sparse lazy walk
polynomial recurrence; three distant vertices per graph pair were also
checked directly, with maximum difference below 1e-14.
The distant stratum has zero variance by the locality proof. Conditional
on each finite graph pair, sampling two vertices without replacement
from each near stratum and weighting by the true stratum population
gives an unbiased estimator. The variance uses the finite population
correction (1-n_h/N_h) S_h^2/n_h, multiplied by (N_h/N)^2 and summed.
Compare an eight-vertex simple random sample using the same actual
draw count.

| History/root | Near vertices / 37326 | Stratified/uniform variance |
|---|---:|---:|
| 1/0 | 308 | .0038008 |
| 1/1 | 348 | .0040068 |
| 33/0 | 368 | .0041465 |
| 33/1 | 360 | .0042509 |
| 107/0 | 417 | .0042629 |
| 107/1 | 335 | .0041616 |

The conditional variance is 235–263 times smaller (15.3–16.2 times
smaller standard error). This is an exact finite-population variance
calculation on selected archived pairs, with floating-point return
evaluation. It is not a measured runtime speedup, a reduction in
independent histories, or a claim of common clocks. The strata and
zero far contribution are particular to this observable and tick.
Heat and waves have nonzero tails in general. Earlier history 107
was chosen because of the recorded concentration, so the next
source-stratification study needs new independent histories, jointly
chosen time-dependent strata and a reviewed budget/variance criterion.
Population-weighted strata should augment, not replace, central and
peripheral cohorts.

## Reproduction and decisions

Run `bash replay.sh` from this directory. The script checks source and
output hashes, uses a disposable output directory and compares deterministic
numeric fields with relative tolerance 1e-7 and absolute tolerance 1e-12.
Timing is machine dependent. [SOURCE.sha256](SOURCE.sha256) identifies
the key unchanged input source and archive files. The full base commit
fixes additional imported dependencies.

| Thread | Decision | Next gate |
|---|---|---|
| N01 | Supported for tested numerical controls | Independent larger-gap references and matched resource benchmarks |
| D01 | Probability-radius and centered-velocity semantics contradicted for frozen interpretation | Versioned correction, exact regression and production review |
| D02 | Supported for the six archived finite populations | Fresh prospective source-stratified test, other times and processes |
| H7/U3 | Inconclusive | Verified independent grammar transfer including full fronts |
| H6 | Not scored | Validated scale measurements |
