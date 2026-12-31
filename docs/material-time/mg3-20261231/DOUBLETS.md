# R03H · A reflection across the half period explains the exact doublets

[Original question](MIXED-PLAN.md) · [Follow-up plan](DOUBLETS-PLAN.md), [5a5e5e3](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/5a5e5e3046ea210b4f3bed1949a57bdda81aeb3c) · [Exact determinants](doublet_replay.py) · [Reflection check](reflection_replay.py)

**Of 60 spatial classes, 12 have a repeated fourth-order acoustic correction. Nine retain a double branch at every real cell twist. The other three split at order five in wave number in squared frequency.** The nine are protected by a reflection relating the two halves of the cell. The local bond matrices still have no common eigenbasis.

This is a finite classification for the specified six-bond model. The nine exact pairings also follow from a symmetry argument valid when the three positive bare compliance eigenvalues are varied together with the same cyclic assignments and relative basis transformation. Such a restriction does not assert robustness to arbitrary independent perturbations.

## 1. Independent census

**Label amendment, 31 December 2026.** The frozen follow-up names the right-cyclic convention used in the initial independent census. To match the original mixed-field code, all displayed six-letter representatives here use left shifts. The conversion is the involution $(1\ 2)(4\ 5)$ on labels, fixing 0 and 3. The two enumerations were compared by direct bond-matrix equality under this map on all 720 labelled words. Reapply the spatial canonicalization after relabelling if comparing representative lists. No input matrix or orbit weight changes.

Label the diagonal compliances by $R_0=\mathrm{diag}(1,1/4,1/25)$ and its left shifts $R_1,R_2$. Put $O=I-2vv^T/(v^Tv)$, $v=(1,2,3)^T$ and $R_{i+3}=O R_i O^T$. Set $K_i=R_i^{-1}$. Space and inertia units are one. For each permutation of the six bonds around the ring, the mean is $rI$, $r=43/100$.

The [independent census](mixed_replay.py) computes the correction matrix without an inverse Laplacian. Write $F_i=\sum_{j=0}^i(R_j-rI)$ in spatial order and $\overline F$ for the mean. Then

$$
H=\frac1n\sum_i(F_i-\overline F)^T(F_i-\overline F),\qquad n=6.
$$

Indeed $F_i-F_{i-1}=R_i-rI$ on the periodic ring. The centred cumulative sum is the unique zero-mean primitive. Its squared norm is the quadratic form of the inverse Laplacian on zero-mean sources, so this expression equals the Green matrix formula in the original plan. This calculation gives 576 labelled simple cases and 144 labelled doublets, 19 characteristic polynomials for $H$ and no scalar $H$. Each spatial class contains twelve label sequences. The census script uses right shifts internally. The determinant script exchanges labels 1 and 2, and 4 and 5, to implement the left shifts above.

The simultaneous commutant is one-dimensional since $R_0$ has distinct diagonal entries and $R_3$ has no zero off-diagonal entry. Any matrix commuting with both must first be diagonal, then scalar. The doublets below therefore require an explanation beyond a common fixed internal basis.

## 2. A certificate at all twists

For a six-letter word, let $L(\zeta)$ be the displacement stiffness matrix with boundary multiplier $\zeta$ in the forward corner and $\zeta^{-1}$ in the reverse corner. Write

$$
X=49\omega^2,\qquad W=\zeta+\zeta^{-1},\qquad
P(X,W)=\det(X I_{18}-49L(\zeta)).
$$

Only three rows can contribute a positive power from the forward corner. The same holds for the reverse corner. Transposition exchanges the two, so the determinant is a symmetric Laurent polynomial of degree at most three in the multiplier, hence a cubic at most in $W$. Four exact rational multipliers $1,-1,2,-2$ determine it. A fifth, $3$, verifies the interpolation independently. Non-unit multipliers here are algebraic probes. The physical restriction is $W=2\cos\theta$.

For the twelve repeated cases the [calculation](doublet_replay.out) takes $\gcd(P,\partial_X P)$ over rational polynomials in $X,W$. It gives the following split.

| Spatial representatives | Gcd in $X$ | Decision |
|---|---:|---|
| 012345, 012453, 012534, 013452, 014532, 015342, 021354, 021435, 021543 | degree 6 | $P=G^2F$, both $G,F$ monic sextics in $X$ and linear in $W$ |
| 031524, 032415, 041325 | degree 0 | No exact common branch at generic twist. The small-wave split starts at fifth order. |

In every first-row case $G(0,2)=F(0,2)=0$ and both $X$ derivatives there equal $-43727168545200$. Hence the doubled factor contains a simple acoustic root at zero, repeated twice in the full determinant. Its other roots also occur with multiplicity at least two for every twist. The two factors have different second $X$ derivatives at zero. The third acoustic branch separates. Polynomial gcd 1 in the second row does not rule out isolated crossings. The code's label `split 0` means that the local test through order six found no split. The global factorization supplies the all-twist conclusion.

## 3. Why the sextic factor is doubled

Rotate each of the nine words to place the three diagonal bonds first. The second triad is the first with a fixed offset $s$ modulo three followed by a change of basis. If $P_0$ cyclically sends a vector $(x,y,z)$ to $(y,z,x)$, define

$$
J_s=O P_0^s D_s,\quad
D_0=I,\quad D_1=\mathrm{diag}(-1,1,-1),\quad D_2=\mathrm{diag}(1,-1,-1).
$$

Direct multiplication gives $J_s^T=J_s$, $J_s^2=I$, $\mathrm{tr}(J_s)=1$ and $J_s R_i J_s=R_{3+((i+s)\bmod 3)}$ for $i=0,1,2$. Diagonal signs commute with the first triad. Thus this relation holds for arbitrary common positive diagonal inputs with the specified $O$. The [word table](reflection_replay.out) checks all nine instances.

Set $\mathcal J=\mathrm{diag}(J_s,J_s)$ on displacements and forces. Each link has the symplectic transfer

$$
M_i=\begin{pmatrix}I-\lambda R_i&R_i\\-\lambda I&I\end{pmatrix},
\qquad\lambda=\omega^2.
$$

Let $A$ be the first-half transfer. The second is $\mathcal J A\mathcal J$, hence the full transfer is $U^2$ with $U=\mathcal J A$. Both $\mathcal J$ and $U$ are symplectic. Three facts now suffice.

1. In channel order $A$ is a direct sum of three $2\times2$ unimodular matrices. The three scalar words are cyclic rotations of each other and have common trace $\tau$. Away from $\tau=\pm2$, the two reciprocal eigenvalues $\mu,\mu^{-1}$ of a block each have multiplicity three in $A$.
2. The fixed space of $\mathcal J$ has dimension four. Its intersection with each three-dimensional eigenspace in six dimensions has dimension at least one. Thus $U$ retains a reciprocal pair with sum $\tau$. Also $\mathrm{tr}(U)=\mathrm{tr}(J_s)\tau=\tau$ by the block traces.
3. The four remaining eigenvalues of $U$ form two reciprocal pairs whose sums therefore add to zero. Call those sums $\nu$ and $-\nu$. Upon squaring $U$, both sums become $\nu^2-2$. This gives the repeated full-period factor. The unpaired sum becomes $\tau^2-2$.

Equivalently the full transfer characteristic polynomial in $\zeta$ contains the square of $\zeta^2-(\nu^2-2)\zeta+1$. The sum $\nu^2-2=[\mathrm{tr}(U^2)-(\tau^2-2)]/2$ is a polynomial in $\lambda$, so the polynomial identity extends to the excluded band-edge values. This argument concerns algebraic multiplicities. At a real Bloch twist the displacement matrix is Hermitian and admits the corresponding independent normal modes.

## 4. A separate local test of the other three

Take $t=2-W$ and put $X=49t/(n^2r)+Vt^2$. The exact determinant vanishes through degree five in $t$. Dividing by $t^6$ gives $q_0(V)+tq_1(V)+\cdots$. The monic form of the cubic $q_0$ is the characteristic polynomial of

$$
\frac{49}{n^4}\left(\frac{n^2-1}{12r}I-\frac{H}{r^3}\right).
$$

For a double root $V_*$, let $A_*=q_0''(V_*)/2$. When $-q_1(V_*)/A_*>0$ the two continuations are $V_*\pm\sqrt{-q_1(V_*)/A_*}\sqrt t+O(t)$. The squared difference in $X$ begins with $[-4q_1(V_*)/A_*]t^5$. Since $t\sim (nk)^2$ for the site wave number $k=\theta/n$, the gap in squared frequency has order $|k|^5$. This happens exactly in the second row of the table. The output gives the rational coefficient of $t^5$ in the squared gap in $X$, with the factor 49 included in $X$.

As a check, let $G_0$ be the scalar zero-mean inverse ring Laplacian, $S$ the shift, and $Y$ the vertical stack of the $R_i$. The antisymmetric part from differentiating the flux resolvent is, up to orientation and a factor $i$,

$$
B=Y^T[G_0(S-S^T)G_0\otimes I_3]Y/n .
$$

For a basis matrix $C$ of the repeated eigenspace the independent squared gap coefficient is $4[49/(n^5 r^3)]^2\det(C^T B C)/\det(C^T C)$. The denominator removes basis normalization. This follows by diagonalizing the projected Hermitian matrix $iB$ in two dimensions. It agrees exactly with the determinant expansion for all twelve representatives.

## Replay

~~~sh
python3 -B mixed_replay.py
python3 -B doublet_replay.py
python3 -B reflection_replay.py
~~~

Python 3.12.16 and SymPy 1.14.0 with assertions enabled. [Moment census](mixed_replay.out) · [Determinants](doublet_replay.out) · [Reflections](reflection_replay.out). The determinant result preceded the reflection explanation. The latter was tested separately on all 60 words, with an exact transfer comparison at $\lambda=3/7$ for all nine matching the two-triad pattern. Additional regression assertions for the counts and the acoustic factors left the output unchanged. This check is not a classification of non-acoustic degeneracy in the remaining 48 words.
