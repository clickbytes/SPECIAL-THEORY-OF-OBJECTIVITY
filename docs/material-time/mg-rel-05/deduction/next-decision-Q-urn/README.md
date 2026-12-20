# Composition fluctuations can cross scaling regimes without geometric criticality

**Evidence status: exact identities, analytic asymptotic orders, and deterministic finite-size calculations.** The topology-free identity rule has a composition fluctuation crossover at the effective flip probability $f=(1-q)\varepsilon=5/24$. For positive f the fixed-root variance decays with power $24f/5$ below this threshold, as $\log M/M$ at the threshold, and as $1/M$ above it. Symmetric stochastic copying can change the amplitude of the second moment through neighbor discordance while retaining these orders. The result gives E4 a quantitative null independent of any geometric phase transition.

The [prospective design](PROTOCOL.md) was frozen at 8511c74dc9 before finite computations. It extends the [identity mean recurrence](../../E2-IDENTITY-ROOT-MEMORY.md). No E4 outcomes or held-out data were read.

![Analytic composition null across sizes](composition-null.png)

## First through fourth moments

Let $S=2C-M=M m$, where C is the count of D edges, $m=2C/M-1$.
An update replaces one uniformly drawn spin A with six edges carrying the
birth spin Y. In identity, Y=A with probability $1-f$ and Y=−A with
probability f. Write $S'=S+KA$, with K=5 on a same-tag birth and K=−7
on a flip. The conditional law of A has mean m, and K is independent of
A. With $a=M/(M+5)$, $b=1/(M+5)$ and $u_k=E[m^k]$,

$$
\begin{aligned}
u'_1&=(a+b\mu)u_1,\\
u'_2&=(a^2+2ab\mu)u_2+b^2\nu,\\
u'_3&=(a^3+3a^2b\mu)u_3+(3ab^2\nu+b^3\rho)u_1,\\
u'_4&=(a^4+4a^3b\mu)u_4+(6a^2b^2\nu+4ab^3\rho)u_2+b^4\tau,
\end{aligned}
$$

where $\mu=5-12f$, $\nu=25+24f$, $\rho=125-468f$, $\tau=625+1776f$.
Each update adds five edges. The single-edge D root starts with all
moments one. The T root is its sign-reflected law by symmetric innovation,
with identical even moments. The native root D-share gap in expectation
is $u_1$ for the D-root convention. The fixed-root variance is
$u_2-u_1^2$. The raw Binder ratio is $1-u_4/(3u_2^2)$.
A mixture of opposite root distributions has variance $u_2$, which
must be distinguished from variance within each fixed root and from
the variance of paired root averages.

## Exact second-moment expression

Put $D_M=E[S^2]/M=M u_2$, $c=2\mu-5=5-24f$.
The scalar recurrence is

$$
 D_{M+5}=D_M+\frac{cD_M+\nu}{M+5}.
$$

For $c\ne0$, $D_M+\nu/c=(D_1+\nu/c)\prod_{j=0}^{t-1}(1+c/(6+5j))$
where $M=1+5t$. If c=0, $D_M=D_1+\nu\sum_{j=0}^{t-1}(6+5j)^{-1}$.
This gives, for fixed f>0,

$$
E[m^2] =
\begin{cases}
\Theta(M^{-24f/5}), & f<5/24,\\
(\nu/5)\log M/M\,(1+o(1)), & f=5/24,\\
\nu/(24f-5)\,M^{-1}(1+o(1)), & f>5/24.
\end{cases}
$$

Here $\Theta$ denotes bounded positive multiplicative factors.
For f below 5/24, the first birth already introduces nonzero variance,
and the conditional mean of all later steps from that event follows the
same first-moment product. The law of total variance provides a lower
bound of order $M^{-24f/5}$; the raw second moment supplies the upper
bound. At and above 5/24, the squared mean decays faster than the stated
leading second moment (by a logarithmic factor at equality).
Thus the same orders apply to fixed-root variance. The f=0 absorbing
single-edge roots have exactly zero fixed-root variance.

The fourth recurrence also shows the identity Binder limit tends to zero
at and above 5/24. For $f>5/24$, $E[S^4]\sim3(\nu/(24f-5))^2 M^2$.
At equality the leading term is $3(\nu/5)^2 M^2\log^2 M$.
Below the threshold, the leading fourth-moment coefficient depends on
the initial state and early fluctuations. These are moment results,
without a separate convergence-in-distribution claim.

## Balanced versus candidate at fixed composition

For copy probability $r=(1-q)(1-\varepsilon)$, let B be the spin
selected by the copy kernel (including rejection as self), set
$\delta_m=E[B\mid G]-m$ and
$\omega=\Pr(A\ne B\mid G)$. The conditional birth law gives

$$
\begin{aligned}
E[6Y-A\mid G]&=(5-12f)m+6r\delta_m,\\
E[(6Y-A)^2\mid G]&=25+24f+24r\omega,\\
E[(m')^2\mid G]&=\frac{(M^2+2M\mu)m^2+12Mr m\delta_m+\nu+24r\omega}{(M+5)^2}.
\end{aligned}
$$

Uniform parent choice and a symmetric row-stochastic copy matrix imply
column stochasticity and $\delta_m=0$ at each state. This includes
balanced and identity. The balanced discordance term is bounded between
zero and $24r$. From M≥16 the scalar second-moment update coefficient
is positive for all f, so comparison with the scalar recurrence using
constant forcings $\nu$ and $\nu+24r$ proves the same second-moment
orders for balanced. The first mean has the same exact product, and
the single-root fixed-variance order argument also applies for f>0.
The amplitude need not match identity. Candidate has the additional
term $12Mr E[m\delta_m]$, which may change the scaling under evolving
topology. Its magnitude and correlations require separate measurement.
This comparison assumes symmetric innovation, uniform parent sampling,
single-size increments and exactly six identically tagged children.
It applies to the composition process, not to graph dimensions or
transport.

## Finite-size null map

The [computed moments](moments.csv) cover 52 distinct exact rational f
values, g1–g9, 468 rows. [E4 projection](phase-grid.csv) maps all 125
registered q/ε pairs across g3–g9 without using E4 observations.
[Summary](summary.json) retains finite-size values and control checks.

| f | Variance at g9 | Binder at g9 | g8→g9 second-moment exponent | Asymptotic exponent |
|---:|---:|---:|---:|---:|
| .025 | .0431885 | .60905 | .119995 | .12 |
| .125 | .000385355 | .28144 | .598396 | .60 |
| .20 | .0000116335 | .032489 | .906875 | .96 |
| 5/24 | .00000866577 | .020688 | .928862 | 1 (log correction) |
| .25 | .00000291586 | .001028 | .987540 | 1 |
| .30 | .00000145042 | .000015 | .999203 | 1 |
| .50 | .000000524496 | .00000038 | 1.000000 | 1 |

The fixed-root variance maximum over the sampled f set moves from f=.07
at g3 (variance .21633) to .03 at g5 (.10462) and .02 at g9 (.04782).
The moment-order crossover remains at 5/24; at that value the g9
normalized coefficient $M u_2/\log M=5.57073$ is still below the
limit 6. The E4 heatmap's apparent variance maximum can therefore drift
toward zero in this topology-independent model. A finite-size Binder
shape and an apparent change in fitted exponent also occur. The next
readout should compare identity observations to these exact curves and
measure excess candidate/other-kernel structure and geometry separately.

## Verification and novelty context

The [C++ recurrence](moments.cpp) is an efficient long-double evaluation
of the analytic moments, using no graph construction. The independent
[Python verification](calculate.py) enumerates rational count states
and transitions for 70 combinations of f and short event counts,
compares gamma-product closed formulas and checks 174 conditional
graph/tag/kernel cases with exact rational parent/neighbor probability
weights. All native off-diagonal probabilities match the independently
specified small-fixture values. The maximum absolute second-moment
difference from the separately implemented scalar recurrence is
1.11e−16; gamma-form evaluations agree within 1.44e−9. At f=0 long-double
recurrence roundoff gives raw g9 variance 3.00e−14. The phase projection
and plot use the exact zero boundary; the original floating value is
retained in moments.csv with the remaining numerical residuals.

The expected two-color increment matrix for identity has dominant
eigenvalue 5 and second eigenvalue (5-12f). The threshold
$(5-12f)/5=1/2$ is the established balanced generalized Pólya urn
small/large boundary. Janson's [mean and variance paper](https://arxiv.org/abs/1602.06203)
(arXiv:1602.06203v2, published 2020, DOI
[10.1017/apr.2020.38](https://doi.org/10.1017/apr.2020.38))
gives broader mean/covariance theory with technical assumptions.
The present moment recurrence is derived directly for this tenable
replacement process, and the bounded-forcing argument is specific to
the symmetric local-copy kernel. No novelty is claimed for the general
urn threshold, nor are general urn distribution theorems imposed on
the graph-dependent candidate kernel.

## Replay

From this directory, one thread and 3 GiB VM cap:

```bash
bash replay.sh
```

Source revision and data hashes are in [SHA256SUMS](SHA256SUMS).
The scientific curves are deterministic numerical evaluations of exact
recurrences, without history-sampling confidence intervals. The
discretized variance maxima are reported on the fixed sampled set only.

## Exact common-stream identity complementarity

The ordinary native growth RNG words omit the root. When the two
single-edge roots use the same parent-slot and branch draws under
symmetric identity, their tags in each aligned physical slot are
complements by induction. Selecting the same index removes complementary
parents, the same flip indicator produces complementary births, and
swapping the final slot into the vacancy then appending six new tags
preserves the slotwise relation. Graph topology can differ throughout.
Consequently the paired-root mean magnetization is identically zero at
each size, and the paired D-share gap is the D-root magnetization on
that draw. The paired-mean Binder ratio is undefined (zero second
moment), even when each fixed root has nonzero fluctuation and retained
memory. The root-average variance should not be used by itself as a
measure of identity geometry or disappearance of memory.

The [prospective pairing amendment](PAIR-ADDENDUM.md) at ef1852c241
uses an unrelated synthetic namespace and native graph replacement.
[Verification code](pair_complement.py) and [raw paired counts](pair-complement.json)
check all 49,728 paired explicit events across 32 draws and six symmetric
parameter pairs through g4. All 24 parameter/size summaries have exactly
zero paired mean variance. The native Binder routine returns unresolved
for every paired mean because its second moment is zero. This confirms
the coupling semantics in the uniform asynchronous physical-slot
schedule; a different coupling or synchronous ordering has its own law.
No E4 pilot data were read.

```bash
OPENBLAS_NUM_THREADS=1 python pair_complement.py | cmp - pair-complement.json
sha256sum -c PAIR-FREEZE.sha256
```

## Secondary archive check and finite-history interval calibration

The [published E2 secondary addendum](ARCHIVE-ADDENDUM.md) at 605cf43c99
checked every computed symmetric identity root pair in the existing
complete-656 pilot readout. [Archived result](archive-identity.json)
verifies exact integer complementarity in all 72 computed pairs,
including the eight symmetric g7 histories; the unplanned g7 zero-flip
cells remain missing. At f=.125 and g7, the observed D-root first,
second and fourth moments are .0382507, .00422867 and .0000246661,
compared with analytic .0323347, .00431606 and .0000398793. Three of
the 15 pointwise percentile intervals omit the exact moment (g3 second,
g6 and g7 fourth). These descriptive intervals share histories and
are not controlled multiple tests.

This motivated a prospective [synthetic calibration](CALIBRATION-ADDENDUM.md)
frozen at 0c3e9b5cea. Under the known identity count transition at f=1/8,
16,000 independently seeded single-root trajectories were generated
without constructing graphs. [Raw counts](synthetic-counts.csv),
[generator](synthetic_urn.cpp), [bootstrap](calibrate.py),
[complete calibration receipt](calibration.json). Each n=8 group
(2,000 groups) and n=32 group (500 groups) uses 10,000 whole-history
bootstrap replicates, with all sizes of an original path retained
together. The two grouping designs use the same synthetic population,
so comparison is descriptive.

| Histories | Size | First moment coverage | Second moment | Fourth moment | Joint three moments | Binder percentile |
|---:|---|---:|---:|---:|---:|---:|
| 8 | g3 | .8705 | .8815 | .818 | .737 | .873 |
| 8 | g5 | .873 | .861 | .761 | .681 | .860 |
| 8 | g7 | .8795 | .8535 | .749 | .688 | .8525 |
| 32 | g3 | .950 | .946 | .926 | .918 | .936 |
| 32 | g5 | .934 | .942 | .914 | .882 | .916 |
| 32 | g7 | .940 | .942 | .880 | .868 | .908 |

Nominal pointwise and joint coverage was .95. The empirical percentile
and fixed-bootstrap-SE simultaneous procedures substantially undercover
some quantities in this synthetic null, especially fourth moments and
the joint interval at n=8. Increasing n reduces the deficiency in this
range but does not restore all nominal coverages at n=32. The result
does not by itself quantify E4 candidate confidence coverage; it
identifies a concrete estimator calibration problem with positive skew
and small samples. A method revision should be tested prospectively on
independent synthetic controls before using it for an H5 claim. Report
descriptive pilot moments and limitations independently of release
decisions. Do not silently relax margins. Exact binomial Monte Carlo
coverage intervals, estimator bias and SD are in the result.
The initial C++ build attempt failed before simulation because mixed
integer types did not match the seed-sequence initializer constructor.
The literal was made uint32_t, preserving the frozen seed words.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python archive_identity.py | cmp - archive-identity.json
scratch=$(mktemp -d)
nice -n 10 python calibrate.py "$scratch"
cmp synthetic-counts.csv "$scratch/synthetic-counts.csv"
cmp calibration.json "$scratch/calibration.json"
```

## Independent synthetic comparison of interval candidates

A separate 32,000-trajectory population (new seed namespace) and fixed
[interval comparison](INTERVAL-ADDENDUM.md) at b3102c113e evaluate four
candidate simultaneous intervals at g7, f=1/8. All groups use 10,000
bootstrap resamples where applicable. The two grouping designs again
share a population and are descriptive comparisons. [Raw counts](interval-counts.csv),
[algorithm](interval_candidates.py), [coverage and width receipt](interval-comparison.json).

| Method | n=32 joint coverage (95% MC interval) | n=64 joint coverage (95% MC interval) |
|---|---:|---:|
| Fixed-SE max-deviation | .858 [.835,.879] | .904 [.875,.928] |
| Studentized max-deviation | .931 [.913,.946] | .948 [.925,.966] |
| Bonferroni BCa | .923 [.905,.939] | .952 [.929,.969] |
| Bonferroni Hoeffding | 1.000 [.996,1] | 1.000 [.993,1] |

No invalid or infinite intervals occurred in these fixtures. Studentized
max-deviation and Bonferroni BCa materially improve coverage on this
synthetic case. At n=64 both Monte Carlo intervals include .95. The
distribution-free Hoeffding intervals have much larger widths, about
.387 for m² and m⁴ at n=64, compared with BCa median widths .00274
and .0000465. Even the latter fourth-moment width is substantial
relative to the exact g7 moment .00003988. Coverage and resolution
remain distinct requirements. This synthetic comparison is
development evidence for alternative estimators, not an actual
campaign method adoption; independently test transfer across other
flip regimes and sample distributions before any formal release.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
scratch=$(mktemp -d)
nice -n 10 python interval_candidates.py "$scratch"
cmp interval-counts.csv "$scratch/interval-counts.csv"
cmp interval-comparison.json "$scratch/interval-comparison.json"
```

## Independent transfer of interval candidates across fluctuation regimes

A third, independent synthetic population with 16,000 histories each
at f=1/40, 5/24 and 1/2 tests the frozen candidates from the prior f=1/8
comparison. [Transfer protocol](INTERVAL-TRANSFER-PROTOCOL.md)
at 68db16313a, [raw counts](interval-transfer-counts.csv),
[algorithm](interval_transfer.py), [complete coverage and width receipt](interval-transfer.json).
At n=64 each regime provides 250 independent groups and 10,000 resamples
per group.

| f | Fixed-SE max | Studentized max | Bonferroni BCa | Hoeffding |
|---:|---:|---:|---:|---:|
| 1/40 | .936 | .968 | .968 | 1.000 |
| 5/24 | .808 | .904 | .884 | 1.000 |
| 1/2 | .840 | .900 | .904 | 1.000 |

At f=5/24 the studentized and BCa joint MC 95% upper bounds are
.9375 and .9209; at f=1/2 they are .9342 and .9375. Both candidates
can still undercover outside the initial design case. No missing or
infinite intervals arose. Hoeffding retains its wide distribution-free
bounds. A single nominal 95% bootstrap procedure has not yet been
validated across these regimes. Consider model-specific null tests
for known identity, broader synthetic calibration and increased
independent sample sizes for general effect estimation. Keep actual
E4/E5/H5 uncertainty distinct from this estimator study.

## Model-specific global identity trajectory diagnostic

Because the identity finite-size count law is known exactly, it admits
a simulated null rank test instead of estimating its distribution
from eight observations. The [prospective null-test design](NULL-TEST-PROTOCOL.md)
at 025a90188e fixes the maximum standardized moment departure across
g3, g5 and g7, using first, second and fourth moments and model
standard errors from moments through order eight. The [eight-moment
recurrence](moments8.cpp) agrees with the existing first, second and
fourth moment values. An independent population of 32,000 identity
trajectories at f=1/8 provides disjoint reference and validation groups.
The [null statistic code](null_test.py), [counts](null-counts.csv),
[moments](moments8.csv) and [full rank receipt](null-test.json) preserve
the fixed scales, reference statistics and validation p-values.

For reference statistics T_i and observed T, the p-value is
`(1 + count(T_i >= T)) / (1 + B)`. Exchangeability under the exact
finite identity null makes this rank test conservative with ties,
unconditionally over the reference and observed samples. Validation
of the realized finite reference pool shows 91/2,000 rejections at .05
for n=8 (4.55%) and 17/500 for n=32 (3.4%). The retrospective
eight-history published E2 symmetric baseline gives global rank
p=.153923. It was analyzed as a known-model development diagnostic,
and no claim of prospective success or equivalence is made from it.
The rank test has a specific null; candidate and other topology
rules require their own scientific comparisons and uncertainty models.
It does not replace full E4 coverage requirements.

The independent C reviewer verified the moment recurrence, variance
orders, balanced symmetry, common-slot complementarity, interval
weighting and studentization, and found no mathematical or major
numeric implementation blocker. BCa floating tie-comparison sensitivity
remains a possible further method check. The original reviewer noted
that corrected interval candidates still undercover in the additional
regimes, so no method promotion follows.

Reproduction from this directory:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
scratch=$(mktemp -d)
nice -n 10 python interval_transfer.py "$scratch"
cmp interval-transfer-counts.csv "$scratch/interval-transfer-counts.csv"
cmp interval-transfer.json "$scratch/interval-transfer.json"
nice -n 10 python null_test.py "$scratch"
cmp null-counts.csv "$scratch/null-counts.csv"
cmp moments8.csv "$scratch/moments8.csv"
cmp null-test.json "$scratch/null-test.json"
```

The independent reviewer also identified a generic gamma-product helper
edge case at early nonpositive integer shifted arguments, outside the
frozen 52-point curve set. The implementation now evaluates the short
exact rational product before its first zero and returns zero after
that event, avoiding undefined gamma ratios. Six additional analytic
boundary tests check this extension. All recorded finite tables retain
their original bytes.
