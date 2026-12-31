# R03H · Tilting the reflection removes nine fourth-order ties

[Plan](TILT-PLAN.md) · [Frozen in fd778e9](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/fd778e938a044cc9ba3efac545ade27c830f6100) · [Reflection argument](DOUBLETS.md) · [Exact calculation](tilt_replay.py) · [Output](tilt_replay.out)

**The leading acoustic speeds stay equal in all 60 classes. Only three of the twelve fourth-order ties survive every tilt along this path.** Six exact doublets at the reference direction and all three pairs previously splitting at fifth order acquire a fourth-order split. Here "order" refers to powers of the site wave number in squared frequency.

Change the reflection normal to $v=(1,2,s)^T$ with $s=3+\varepsilon$. Set $d=5+s^2$, $O=I-2vv^T/d$. This section uses $s$ for the tilt parameter, distinct from the discrete offset in the reflection argument. The six compliances are the three left cyclic shifts of $R_0=\mathrm{diag}(1,1/4,1/25)$ followed by their conjugates under $O$. Every permutation has mean $rI$ with $r=43/100$. Varying $s$ leaves this mean and the positive eigenvalues of each bond unchanged.

| Classes at $s=3$ | Count | On $[2.41,3.03]$ excluding 3 |
|---|---:|---|
| Double branch, offset zero | 3 | Exact double branch |
| Double branch, nonzero offset | 6 | Three distinct fourth-order corrections |
| Fourth-order tie, fifth-order split | 3 | Three distinct fourth-order corrections |
| Three distinct fourth-order corrections | 48 | Three distinct fourth-order corrections |

The persistent representatives are **012345, 015342 and 021354**. After a cyclic rotation their second triad is the first in the same order, conjugated by $O$. This matrix is a symmetric involution of trace one for every real $s$. Thus the offset-zero proof in [DOUBLETS](DOUBLETS.md) applies for every real $s$ and every cell twist. The discriminant alone would only prove an acoustic tie through order four.

## Exact interval test

For $n=6$ put $A_i=100d^2(R_i-rI)$ in spatial order. These integer polynomial matrices have degree at most four and sum to zero. The Green matrix of the periodic Laplacian has entries $G_{ij}=\mathrm{const}-p(n-p)/(2n)$ for $p=|i-j|$. The constant drops out, so the scaled fourth-order moment is

$$
\widetilde H=2 n^2(100d^2)^2H
=-\sum_{i<j}p(n-p)(A_iA_j+A_jA_i).
$$

Each entry has degree at most eight. The characteristic discriminant, the product of the three squared pairwise eigenvalue gaps, has degree at most 48. Scaling is strictly positive on the real axis. The script reconstructs each discriminant by exact forward differences at integers 0 through 48. Direct evaluation at $s=301/100$ checks the reconstruction for all 60 classes. Exactly three discriminants vanish there.

Three discriminants vanish identically. To exclude a triple eigenvalue there, take the three off-diagonal entries and two independent diagonal differences of $\widetilde H$. Their polynomial gcd is a nonzero constant times $(s^2+5)^2$ in each case. The other nine ties at $s=3$ have discriminants vanishing to exactly second order. Since the third eigenvalue is separated, the gap in the tied pair of fourth-order coefficients is proportional at leading order to $|\varepsilon|$. The statement concerns these coefficients. It does not estimate the crossover between fourth and fifth order at fixed finite wave number.

Across the nonzero discriminants there are 22 distinct irreducible factors with real zeros. Rational root isolation to interval width at most $10^{-12}$ certifies the table. The nearest exception above 3 is $\sqrt{58825/6384}\approx 3.03552999588$, the nearest below is about 2.40192612522. The [output](tilt_replay.out) lists the polynomials and rounded root locations. These are candidate changes in the multiplicity of the fourth-order corrections. The test does not classify the full spectrum there or cover arbitrary orthogonal mixing.

## Replay

Run `python3 -B tilt_replay.py` with assertions enabled. Tested on Python 3.12.16 and SymPy 1.14.0. The second run added the scalar test and regression assertions for the counts and the interval. This is a calculation for a specified model with no new laboratory observations.
