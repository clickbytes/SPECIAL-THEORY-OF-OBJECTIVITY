# N03 exact-residual inertia certificates on native g6/g7

20 December 2026. **Both selected root0/base g6 and g7 normalized
Laplacian gaps have certified inertia brackets at the exact binary64
thresholds used in N02.** The proof is based on exact reconstruction
of a sparse factorization residual and outward-verified rational
comparison inverse bounds. It establishes finite-graph spectral
index at those thresholds; it does not determine an asymptotic
exponent or certify all other N02 fixtures.

[Prospective protocol](CERT-PROTOCOL.md) committed at `934597cc3c`.
[Implementation](certificate.py) and [five tests](test_certificate.py)
committed at `8032b54139`. [Raw exact results](certificate-large.json)
contain dyadic thresholds, exact rational upper bounds, residual row
norms, factor entry counts, timings, RSS and native input hashes.
[Certificate index](certificate-index.json) hashes each endpoint
receipt. The same native source identities are fixed in the
[N02 readout](gap-large.json); no native outputs were changed.

## Proof of the sufficient sign certificate

Let A be the exact rational generalized pencil D−adjacency−tD,
where t is the exact rational value represented by its binary64
threshold and degrees are integer. The sparse floating factorization
supplies a valid permutation P, an explicitly checked unit lower
triangular binary64 L and nonzero diagonal d. Define the exact
residual E=PAPᵀ−L diag(d)Lᵀ. The code computes each row of E by
exact Fraction arithmetic from the original integer graph and the
binary64 factor values. There is no assumption of small floating
factor error; E is reconstructed independently.

For C=(I−|L−I|)^(-1), the strictly lower triangular finite Neumann
series gives the entrywise inequality |L^(-1)|<=C. Choose a positive
dyadic diagonal R with r_i²|d_i|>=1 (verified exactly). Congruence
then gives

  R L^(-1) P A Pᵀ L^(-T) R = R diag(d) R + F,

with |F|<=R C |E| Cᵀ R. To bound its maximum row sum, first solve
z=CᵀR1, then multiply v=|E|z, then solve y=Cv and take
b=max_i r_i y_i. The two triangular solves use exact Fraction
accumulation per row and explicitly upward-verified binary64 bounds
on each intermediate result. The weighted residual row action is
also exact Fraction arithmetic before outward conversion. Every
conversion verifies Fraction(candidate)>=exact positive value;
subnormal positive bounds, overflow and uncertain conversion are
withheld. Computation stays sparse, with no dense large matrices.

Thus ||F||₂<=b because F is symmetric and its induced infinity norm
is bounded. All diagonal magnitudes of R diag(d) R are at least
one. If b<1, Weyl's eigenvalue perturbation bound preserves every
sign. Sylvester's law of inertia transfers the sign count back to
the original rational pencil. This proof assumes the explicitly
checked binary64 value representation and exact Python integer/
Fraction arithmetic. It does not depend on floating residual
tolerances, random action tests or an assumed accurate factorization.

A lower endpoint with exactly one negative eigenvalue is below
the first positive normalized Laplacian level on a connected graph;
an upper endpoint with at least two negatives is above it.
Certification is for exact finite dyadic endpoints, not for the
floating reported midpoint itself.

## Small exact controls

Fifty queries were compared to independent exact Fraction inertia.
Twenty-seven were certified and correct. Eighteen were held due to
factor or representation/structural checks and five had finite
bounds >=1. All 17 singular queries were withheld. No certified count
was wrong. The historical D near-pole thresholds, which the original
scalar guard miscounted, were withheld here with respective exact
bound magnitudes above 2.46e15 and 8.39e15. These controls demonstrate
safe abstention, not unconditional success.

The five targeted tests validate exact directed rounding (including
underflow/overflow rejection), triangular comparison inverse on an
explicit small matrix, exact permuted residual row accumulation
against independent Fraction dense arithmetic, dyadic scale
inequalities and the independent small exact count battery.

## Native certified brackets

Both selected root0 baseline graphs passed the first predeclared
relative half-width 1e-4. The table gives decimal renderings; the
exact dyadic threshold fractions and exact rational b numerators and
denominators are preserved in the raw results.

| g | Endpoint threshold | Certified negative count | Exact-bound b (decimal) |
|---|---:|---:|---:|
| 6 | 1.948250213830136e-6 | 1 | 2.521648469846e-6 |
| 6 | 1.9486399028418033e-6 | 2 | 2.979289600660e-6 |
| 7 | 1.9343883167024522e-7 | 1 | 1.982890478574e-4 |
| 7 | 1.934775233057428e-7 | 2 | 2.287731365270e-4 |

All four upper bounds are strictly <1. Maximum exact residual row
sum is 1.689e-15, computed from the exact factors and rational
input. g7 has 223,950 vertices and 610,181 lower factor entries.
Endpoint computation took 4.16–5.71 s at g6 and 27.32–27.50 s at
g7, max process RSS 335,420 KiB, within the 3 GiB VM cap.
Both brackets certify the first positive level, with width 0.02%
relative to their respective numerical estimates. This is stronger
than the prior N02 purely numerical index check for these two
graphs. It does not certify the other six N02 inputs or independently
validate scientific H4/H7 observables. A separate extension would
need its own recorded scope.

The endpoint receipts include all exact bound data and are hashed.
The large sparse witness factor arrays are regenerated from
immutable snapshot and code rather than stored in this archive.
Reproduction applies the same deterministic sparse factorization and
reconstructs the exact residual again. Each successful replay
provides a new self-contained rational sign certificate even on a
platform giving a different valid factorization.

## Replay

From this directory:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c CERT-EVIDENCE.sha256
python -m pytest -q test_certificate.py
python verify-certificate.py
nice -n 10 python certificate.py --native-root /path/to/verified/native/mg-rel-05 --gap gap-large.json --output /disk/path/new-certificate.json --minutes 10
python verify-certificate.py /disk/path/new-certificate.json
```

Source graph hashes and exact threshold identities must match.
Floating factorization can vary, so mathematical certification
success and exact b<1 are checked, not equality of machine-specific
factor or time values. Any held replay is new evidence rather than
a replacement for the archived successful certificate.
