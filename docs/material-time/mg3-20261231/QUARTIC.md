# R05F · A uniform fourth-order constraint halves the leading coefficient

31 December 2026 · [Exploratory plan](QUARTIC-PLAN.md) · [Baseline result](OPTIMAL.md) · [Signed construction](SPLIT-REVIEW.md) · [Checks](quartic.py) · [Output](quartic.out)

## The extra assumption

Fix the light and heavy rest energies $0<m<M$, radius $R>0$ and the calibrated, strictly convex setting of [R05C](STABILITY.md). Add an independently specified constant $C>0$ with units of inverse energy cubed. Require the light energy deviation $h(P)=E_m(P)-S_m(P)$ to satisfy

$$
|h(P)|\le C |P|^4,\qquad |P|\le R,
$$

uniformly over the alternatives at **every tolerance**. Here $P$ denotes momentum multiplied by c and $S_u(P)=\sqrt{u^2+|P|^2}$. The condition does not follow from matching the rest inertia. Individual smooth even branches may each have a fourth-order remainder with constants growing without bound as the tolerance shrinks. Conversely a bound on this remainder is weaker than a uniform bound on all fourth derivatives.

Let $\delta_E,\delta_F$ bound the energy-gap and stationary-lag-gap discrepancies relative to the same conventional record used in [the signed extension](SPLIT-REVIEW.md). Write $\delta=\delta_E+\delta_F$. For any allocation of the budget and fixed m, M, R, C, set

$$
J_4=\frac{\delta\log(m/\delta)}{4\log(M/m)}.
$$

As δ decreases to zero the worst light-branch deviation from the conventional shell is $J_4+O(\delta)$, the compatible set has diameter $2J_4+O(\delta)$, and the conditional minimax radius for this record is $J_4+O(\delta)$, all in uniform norm on the ball. The same leading terms hold for both branches jointly under the maximum norm, since the heavy deviation differs from the light one by at most $\delta_E$. The construction satisfies the fourth-order restriction on the heavy branch as well, so imposing it there too does not alter the leading coefficient.

## 1. Upper and lower comparisons for an arbitrary admissible pair

Use $a=m/M$, $\Delta=M-m$ and the conventional cost
$$
c(P,Q)=S_m(Q)+S_\Delta(P-Q)-S_M(P).
$$
From [the comparison argument](STABILITY.md), $h(P)\le h(aP)+\delta$, and for the true minimizing split Q inside the ball,
$$
h(P)\ge h(Q)+c(P,Q)-\delta,\qquad
c(P,Q)\ge\frac{\kappa}{2}|Q-aP|^2,\quad
\kappa=\frac{m^2}{(m^2+R^2)^{3/2}}.
$$
Only the known reference shell enters κ. Applying the trial split k times gives $h(P)\le C a^{4k}R^4+k\delta$.

For the other direction take k successive true splits $P_0=P,\ldots,P_k=Z$. The endpoint satisfies
$$
Z-a^k P=\sum_{i=1}^k a^{k-i}(P_i-aP_{i-1}).
$$
Cauchy–Schwarz and the geometric sum bound give a total cost of at least $\kappa(1-a^2)|Z-a^kP|^2/2$. Consequently
$$
h(P)\ge h(Z)+\frac{\kappa(1-a^2)}{2}|Z-a^kP|^2-k\delta.
$$

Choose a fixed integer j with $\rho^j/m\le\kappa(1-a^2)/4$ where $\rho=(S_m(R)+m)/(S_M(R)+M)<1$. Such j is independent of δ. Two cases exhaust the possibilities.

- If $|Z|\le2 a^k R$, the fourth-order bound gives $h(Z)\ge-16 C a^{4k}R^4$.
- Otherwise $|Z-a^kP|\ge|Z|/2$. The quadratic lower estimate from R05C gives $h(Z)\ge-\rho^j|Z|^2/(2m)-j\delta$. Its quadratic part is absorbed by the accumulated cost.

Thus $h(P)\ge-16 C a^{4k}R^4-(k+j)\delta$. Choose $k=\lceil\log(m/\delta)/(4\log(M/m))\rceil$. Then both geometric terms are $O(\delta)$ and $k\delta=J_4+O(\delta)$. The proof works in any fixed finite spatial dimension. A known uniform remainder only on a fixed smaller positive radius would also suffice asymptotically, since the trial and the small-Z case enter that radius for large k.

## 2. Matching alternatives

Normalize by m, with $p=|P|/m$, $y=M/m$, $d=\delta/m$, $C_0=C m^3$, $\varepsilon=d/(2\log y)$ and $L=\max(80y,8/C_0)$. For speed magnitude r, $s=\sqrt{1-r^2}$, both signs σ and $1\le u\le y$, set
$$
t=\frac{(rs)^4}{\varepsilon L},\quad
A=\frac{\varepsilon}{2}\left[\log(1+t)-\frac{t}{1+t}\right],\quad
F_u=us+\sigma A .
$$

Write $E_u(p)=\sup_{0\le r<1}(F_u(r)+pr)$ and $h_u=E_u-S_u$ in normalized units. With $D_r=1-2r^2$, direct differentiation gives
$$
A'=\frac{2 r^3 s^2 D_r t}{L(1+t)^2},\qquad
A''=\frac{2r^2 t}{L(1+t)^2}
\left[-2r^4+r^2-1+\frac{8D_r^2}{1+t}\right].
$$
The polynomial inside the brackets has absolute value at most 2 before the last term is added. Thus $|s^3 A''|\le5/L$ and $|s A'/r|\le1/(2L)$. Both lags are strictly concave, with the original divergent slope at the speed boundary. At fixed ε the added term starts at $r^8/(4\varepsilon L^2)$ near rest and vanishes as $O(s^8/\varepsilon)$ at the speed boundary. Rest energies and inertia are unchanged. The high-momentum excess over the reference is $o(1/p)$.

**Fourth-order restriction.** The conventional optimizing speed is at most p. The actual optimizer satisfies $p=(1-z)ur/s$, where $z=\sigma s A'/(ur)$ and $|z|\le1/(2L)$. Thus $r\le2p$. Since $0\le A\le (rs)^4/(2L)$, evaluating the difference between the two maxima at their respective optimizers gives
$$
|h_u(p)|\le 8 p^4/L\le C_0 p^4 .
$$
This is uniform in d even though the eighth-order Taylor coefficient grows.

**Gap bound.** The two key estimates of [the signed construction](SPLIT-REVIEW.md) still hold:
$$
|z|\le\frac{2t}{L(1+t)^2}\le\frac1{1+t},\qquad
r s^2 A'=2\varepsilon D_r\left(\frac{t}{1+t}\right)^2.
$$
The same segment comparison gives $|\partial_u h_u|\le2\varepsilon/u$ and hence $\|h_y-h_1\|_\infty\le d$ globally. The velocity-matched gap is exact before the budget split.

**Separate budgets.** Keep $E_1$ and replace the heavy branch by $S_y+q h_y+(1-q) h_1$, $q=\delta_E/\delta$. The energy-gap error is at most $qd$ and the uniform change of the heavy energy is at most $(1-q)d$, which bounds the lag-gap error by minimization. A convex combination of the deviations preserves their quartic bound. To check strict convexity let $b=1/(2L)$. As in the signed construction the ratio of the actual to conventional light lag factors lies in $[1-b,1+b]$. Therefore
$$
\frac{|h_1''|}{S_1''}\le\frac{(1+b)^3-1+10b}{1-10b}<16b,
\qquad
\frac{S_1''}{S_y''}\le y .
$$
Since $16by\le1/10$, $S_y+h_1$ has positive radial curvature. Zero derivative at rest gives positive transverse curvature away from zero. Both terms in the blend preserve the correct rest derivative, limiting speed and large-momentum mass shell.

**Separation.** At any fixed $p>0$ in the tested ball the conventional and actual light optimizers stay in a compact subinterval of (0,1). At either optimizer $A=(\varepsilon/2)\log(1/\varepsilon)+O(\varepsilon)$ with fixed L. The two signed light shifts are therefore $\pm J_4/m+O(d)$. This gives the necessary pair separation for the same record. Half the diameter bounds any conditional minimax radius from below, and using the standard shell achieves the matching upper bound.

The remainder restriction here is additional information on the admissible models. The estimates do not show that nature satisfies it or that a clock comparison determines C. A shrinking near-rest interval or a growing C would need a separate analysis.

## 3. Computational review

The [frozen plan](QUARTIC-PLAN.md) used the provisional R05E label, already assigned to FALL. This report uses R05F. Only the identifier changed.

[The script](quartic.py) verifies both derivatives symbolically, solves the stationary momentum equation by a contraction in $r/s$, evaluates the conventional comparison bounds and checks the signed examples. It tests budgets $q=0,0.4,1$, including a separate numerical minimization of the blended heavy lag at speed 0.6. All 18 cases and 108 blended lag checks passed. Use Python 3.12 with SymPy 1.14 and mpmath 1.3 and compare `python -B quartic.py` with [the saved record](quartic.out).

| Mass ratio | R/m | C₀ | Half of the witness separation at R, divided by J₄, for d = 10⁻¹² | Same ratio for d = 10⁻¹⁰⁰ |
| --- | ---: | ---: | ---: | ---: |
| 4/3 | 1 | 1 | 0.67446 | 0.96093 |
| 2 | 0.5 | 0.001 | 0.51773 | 0.94213 |
| 301/300 | 1 | 1 | 0.52335 | 0.94280 |

These are lower witnesses at specific inputs. Convergence can be slow, especially for a small mass gap or a small allowed remainder. The asymptotic coefficient alone does not provide a finite-precision error bar. No measurement was used.
