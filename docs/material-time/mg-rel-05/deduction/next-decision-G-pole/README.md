# G-pole — exact interior-pole bounds explain two failed quadratic reductions

**MG5-G-DEV-20261220-04. Exact arithmetic pole witnesses and numerically corroborated finite-gap brackets.** A positive integer Dirichlet test vector gives a rigorous lower bound on the first eliminated interior pole. The associated Schur-series inequalities produce g5 gap intervals whose floating endpoints are independently corroborated by guarded dynamic inertia in all 832 archived edited arms. The intervals contain all archived independent gaps. In two known worst approximation failures, exact rational Rayleigh witnesses additionally prove that the quadratic approximation has crossed a true interior pole, and exact rational full-graph inertia confirms that it overestimates the gap.

The exact integer bounds on the pole are genuine arithmetic certificates of the stated inequalities. The archive-wide gap intervals rely on floating K,H,J, guarded eigenvalue signs and numerical v3 endpoint counts. They are numerical evidence for an analytically valid bracket construction. They are not certified rational gap intervals.

## Derivation

The [frozen design](PROTOCOL.md) and [code](pole.py) were committed in 280dbfeedc before computation, extending [G-modes](../next-decision-G-modes/README.md) at 3fe6ed5132. For the passive g5 graph, write L=D−A and restrict it to vertices created after g3. All edited terminal assignments share this interior block. Let δ* be its smallest generalized Dirichlet eigenvalue, with positive diagonal D_i.

Choose an integer vector w>0 from a rounded sparse torsion solve L_ii t=D_i 1. Find exact integers p,q with q L_ii w≥p D_i w and q=2^40. A symmetric M-matrix with offdiagonal entries −a_ij satisfies

\[
x^T (L_{ii}-\delta D_i)x =
\sum_{i<j} a_{ij}w_iw_j\left(\frac{x_i}{w_i}-\frac{x_j}{w_j}\right)^2
+\sum_i\frac{(L_{ii}w)_i-\delta d_iw_i}{w_i}x_i^2\geq 0,
\]

where δ=p/q. The inequality is exact, regardless of rounding used to produce w. Every integer product in the sparse matvec is bounded before evaluation and larger rational products use arbitrary precision Python integers. The exact lower pole bound δ is distinct from a companion inverse-operator eigenvalue estimate of δ*.

In harmonic coordinates, B=D_i P_i, where P extends original vertex values into the interior. For 0<λ<δ,

\[
S(\lambda)=K-\lambda H-\lambda^2B^T(L_{ii}-\lambda D_i)^{-1}B,
\]
\[
K-\lambda H-\frac{\lambda^2}{1-\lambda/\delta}J
\preceq S(\lambda)\preceq K-\lambda H-\lambda^2J,
\]

with J=B^T L_ii^{-1}B. This follows by inverse Loewner ordering of the positive interior matrices. If the second eigenvalue of the lower matrix is robustly positive, λ is a lower gap bound. If the second eigenvalue of the upper matrix is robustly negative below δ, λ is an upper gap bound. The harmonic Rayleigh upper bound is available even when the sufficient pole condition fails. Agent C independently reviewed these derivations, integer arithmetic safety, and the distinction between exact pole inequalities and numerical gap interval validation.

## Archive brackets

All 288 untouched g5 root controls are reconstructed and matched against archived hashes. All 832 edited arm records reproduce prior harmonic and quadratic values. The native [guarded dynamic v3](../../runs/NEXT-96/hour1/C/reduction-audit/README.md) checks endpoint inertia without use of archived gap values in bracket construction. Each accepted lower endpoint has exactly one negative direction and each upper at least two.

| Cohort | Brackets admitted | Quadratic upper | Median relative width | Width <1% | Width <5% | Width <10% |
|---|---:|---:|---:|---:|---:|---:|
| A4r2 | 768/768 | 765 | .7826% | 440 | 692 | 740 |
| cut8pilot | 64/64 | 64 | .9743% | 33 | 62 | 63 |
| Combined | 832/832 | 829 | — | 473 | 754 | 803 |

Relative width means (upper−lower)/lower. Every interval contains its archived independently checked g5 gap. Three arms use harmonic fallback. Maximum interval widths are 186.51% A4r2 and 22.92% cut8pilot. The median exact lower pole bound relative to independent numerical estimate is .8133 and .8114 respectively, with maximum inverse eigen residual below 3.58e−16. Six A4r2 harmonic estimates and three quadratic estimates exceed the conservative lower pole bound, along with one cut8 harmonic estimate. A failed sufficient condition does not on its own establish a pole crossing. [brackets.csv](brackets.csv) and [summary.json](summary.json) retain the integer p/q, vector hash, pole estimate, endpoint count and minimum numerical pivot for every arm.

## Two exact counterexamples

These diagnostics were selected because the preceding archive analysis already identified their approximation errors. At the retrospectively registered rational threshold between the measured and quadratic gaps, independent exact sparse Fraction congruence gives two negative directions, zero zero-pivots and 6,220 positive directions for each full 6,222-vertex edited graph. Therefore the exact first positive gap is strictly less than the threshold, which itself is below the stored quadratic estimate.

| A4r2 h, root0 far | Archived gap | Quadratic | Exact rational threshold | Inertia below threshold |
|---|---:|---:|---:|---:|
| 121 | 3.31166e−5 | 6.13929e−5 | 47254/1e9 | 2 |
| 70 | 4.65690e−5 | 6.80722e−5 | 57320/1e9 | 2 |

The independently selected rational Rayleigh witnesses in [pole-witness.json](pole-witness.json) also give exact upper bounds on δ*. Convert an approximate interior mode into an integer raw-coordinate vector by rounding at scale 2^40. Compute w^T L_ii w and w^T D_i w exactly. Their rational quotient is an upper bound on the first pole regardless of how the vector was obtained. Integer cross-multiplication establishes that the quotient is strictly below the stored quadratic estimate in both cases.

| A4r2 h | Exact integer lower pole bound, displayed decimal | Exact rational upper pole bound, displayed decimal | Quadratic root |
|---|---:|---:|---:|
| 121 | 2.9635761e−5 | 3.4764396e−5 | 6.1392941e−5 |
| 70 | 5.3189884e−5 | 6.2503096e−5 | 6.8072166e−5 |

Thus the polynomial approximation truly extends beyond an eliminated pole in each worst case. This gives a concrete limitation of its radius of applicability. The wide numerical intervals retain these failures without suppressing the graph observations. The analysis does not show that every spectral reversal is an internal pole effect.

## Decision and replay

The archive study supports a cautious screening method with explicit bracket width and numerical admission checks. For a fresh chronological later-prefix forecast, lock harmonic and quadratic approximations and independent target solver, retaining both point estimates and widths. The archived results do not authorize a new production solver release. A gap requiring accuracy better than a wide bracket still needs a fully resolved dynamic or independent full sparse calculation.

The initial bracket calculation took 3m39.56s and completed all 832 CSV records, followed by a JSON NumPy integer serialization failure. The [mechanical correction](SERIALIZATION-CORRECTION.md) recovers the CSV and changes no numerical estimator. The exact rational full-graph tests took 21.3 seconds and the integer Rayleigh witnesses less than one second.

Run `bash replay.sh` from this folder to verify current source and evidence manifests, execute the bracket calculation and both exact diagnostics in a temporary sibling folder, and compare the four result files byte-for-byte. The archived original frozen source hash is retained alongside the corrective manifest, with source commit 280dbfeedc identifying the original implementation. Rational checks have their own bounded process time. All operations use one BLAS thread, 3 GiB VM and nice priority 10.
