# R03B–G · Three equal long-wave speeds can hide unequal spectra

[First cell plan](CELL-PLAN.md) · [length 18](EXTEND.md) · [late classes](RARE-PLAN.md) · [length 21](N21-PLAN.md) · [proof for a tuned case](TUNED.md) · [real band test](CROSSINGS.md) · [stretching and tiling](STRETCH.md)

Three independent scalar chains run along a periodic one-dimensional cell. At every link, all three stiffnesses 1, 4 and 25 must be used, one per chain. In each chain they occur equally often. The latter is a design constraint. Their ordering is free. We ask how far into the dispersion relation their agreement can persist.

## A reproducible example

Each character denotes a link type in order of increasing stiffness. Every row has six copies of each character. Every column has three different characters.

| Field | Word |
|---|---|
| A | 001120210212001122 |
| B | 212001122001120210 |
| C | 120212001120212001 |

A and B differ by a translation. C repeats a shorter word. All three have the same sound speed. At a *common phase across the cell* of 0.1 radians the relative phase speed difference C/A−1 in the lowest band is about 2.459 × 10⁻¹³. At 0.01 radians it is 2.456 × 10⁻¹⁹. There is no positive frequency at which all three agree for the same real phase, even including the band edges, for these stiffnesses. The [root certificate](crossings.out) tests this last assertion. Agreement near zero follows a sixth power and becomes easy to mistake for identity at finite precision.

## Dispersion test

Write λ=ω², gᵢ for link stiffness and rᵢ=1/gᵢ. Across a unit-inertia site the force changes by −λu and the displacement then increases by rᵢ times the outgoing force. The transfer matrices and one-cell condition are

$$
M_i=\begin{pmatrix}1-r_i\lambda&r_i\\-\lambda&1\end{pmatrix},\qquad
T(\lambda)=\operatorname{tr}(M_n\cdots M_1)=2\cos\theta .
$$

Each matrix has determinant one. Here θ is the phase across the entire cell and k=θ/n. The constant term is 2. The negative first derivative at zero is n∑rᵢ = 0.43 n², hence ω/|k| tends to 10/√43 for all three fields. This is the harmonic-mean stiffness formula. Constant assignment without balance gives speeds 1,2,5. A single exchange at the first link of the six-link witness changes the speeds to 1.811, 1.342, 1.525. Equality at leading order comes from equal total compliances, not equal per-link spectra alone.

A first trace difference at λʲ produces a relative acoustic speed difference of order θ^(2j−2), by inversion at the simple root. If Δⱼ is the difference of the two order-j coefficients and S the common negative first derivative, the leading coefficient of the speed ratio minus one is Δⱼ/(2Sʲ). The direct lowest-band residuals at θ=0.1 and 1 for the six- and nine-link witnesses were below 2 × 10⁻¹³. A [separate high-precision check](bands_replay.out) covered 198 eigenvalues across **all** bands at n=6,9,18. The integer programs multiply every compliance by 100 and divide λ by 100. In those coordinates S=43 n².

## Exhaustive counts by first difference

Labels and origins count separately. A short-period cell repeated to length n is included. Columns are mutually exclusive. Counts are combinatorial population sizes. They are not independent simulations, replications or measured events.

| Links | Balanced labelled triples | Order 2 | Order 3 | Order 4 | Identical throughout |
|---:|---:|---:|---:|---:|---:|
| 3 | 12 | 0 | 0 | 0 | 12 |
| 6 | 900 | 828 | 0 | 0 | 72 |
| 9 | 94,080 | 93,420 | 216 | 0 | 444 |
| 12 | 11,988,900 | 11,985,804 | 504 | 0 | 2,592 |
| 15 | 1,704,214,512 | 1,704,191,760 | 7,200 | 0 | 15,552 |
| 18 | 260,453,217,024 | 260,452,845,432 | 277,668 | 540 | 93,384 |
| 21 | 41,886,697,881,600 | 41,886,696,236,616 | 1,084,860 | 252 | 559,872 |

There are no later first differences in this census. Among triples identical throughout, every pair was related by rotation or reversal at these sizes and weights. That observation does not classify longer cells, general periodic Jacobi matrices or other weights. Equality of dispersion eigenvalues alone does not ensure the same boundary or local detector response.

At n=6 the first displayed split is (001122,122001,210210). At n=9 the first order-three witness is (001120212,220012101,112201020). In the latter the second coefficient is identical for arbitrary link compliances. The witness is first in enumeration order, with no minimization of labels. The six-link example is of minimum possible length in this ensemble since only multiples of three qualify and n=3 never splits.

## What survives a change of stiffness

The 540 length-18 cases reduce to five classes, 108 labelled versions each, under a shared rotation or reversal and relabelling of fields. In all five the first three coefficients agree symbolically for arbitrary positive compliances. [Exact polynomials](rare.txt) and [class checks](classes.txt) give the following refinement after selection.

* In the first three, two fields have identical trace. Up to relabelling the three **compliance values**, the whole difference polynomial equals that of the displayed example. For non-uniform positive values the first split is fourth order except on the conic in [the proof](TUNED.md), where it is fifth order. The latter gives an eighth-power relative speed difference. This tuning is outside the baseline census.
* In classes four and five, normalize the third compliance to one. Simultaneous vanishing of the two fourth-order differences requires both univariate resultants to vanish. Their only positive roots are one. Thus any non-uniform positive triple splits at fourth order in these classes.
* The 252 length-21 cases give one spatial and label class. Its coefficients through order three again agree for arbitrary values. [Direct fourth-order check](n21check.txt). No classification of tuning at length 21 is claimed.

## Audit trail

For n=3m the number of first words is n!/(m!)³. In each group of positions having the same first letter, the second row has two choices per position. It is balanced exactly when the number k of cyclic successors is the same in all three groups. The third row is then forced. The multiplier is ∑ₖ binom(m,k)³. The programs use the following independent checks.

1. [Direct rows](cells.cpp) assign first-row spatial orbits and enumerate the second-row choices explicitly through n=18. [Output through 15](cells.txt) and [18](extra.txt). Python [direct checks](check_cells.py) enumerate all column permutations at 3 and 6. The first compilation needed an unavailable Boost header. A signed 128-bit implementation replaced it. An incorrect base-three complement used column sum two instead of three, tripped balance assertions, and was corrected before the archived run.
2. [Collision classes](collision.cpp) generate balanced necklaces and filter reflections. They group rows by the exact second coefficient ∑ᵢ<ⱼ rᵢ rⱼ (j−i)(n−j+i). Every triple surviving order two must lie within one group. For each first representative, expand each second representative into its distinct orientations, reject equal letters at a position, reconstruct the third, and check its second coefficient. Only survivors need full transfer multiplication. Earlier splits are obtained by subtraction from the known total. Weight by the orbit of the first row. [All counts through 18 agree](collision.txt). [21 uses this second method](n21.txt), with a separate [denominator and orbit verification](n21check.py).
3. [Independent rooted-forest expansion](forest_replay.cpp) enumerates all balanced triples directly through n=12, with [matching totals](forest_replay.out). The [low-mode audit](low_replay.py) works in unscaled compliance units. The first length-18 example was selected after inspecting the census. The subsequent calculations do not estimate how often a selected motif occurs in nature.

For the transfer recurrence, the absolute entrywise sum of polynomial coefficients in one matrix is bounded by 2+2r in scaled units. The product bound is at most 2(202·52·10)^7 below 2^127 for all balanced words through length 21 and all prefixes. Each shear substep is bounded by the same growth allowance. The integer counts fit signed 64 bits. Both censuses ran with signed overflow checks. The independent small census has its own smaller domain.

Higher-order dispersive corrections to homogenized wave equations are established. See [Santosa and Symes](https://doi.org/10.1137/0151049) and [Dohnal, Lamacz and Schweizer](https://doi.org/10.1137/130935033). The checks here concern specified finite lattices. We have not established mathematical precedence, microscopic Lorentz symmetry or a physical limiting speed.
