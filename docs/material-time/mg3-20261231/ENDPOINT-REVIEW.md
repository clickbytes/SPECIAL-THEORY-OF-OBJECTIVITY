# R05D · Independent check of the vanishing endpoint correction

31 December 2026 · [Verification plan](ENDPOINT-PLAN.md) · [Main proof](OPTIMAL.md) · [Code](endpoint_review.py) · [Output](endpoint_review.out)

**Verdict.** The endpoint modification retains the leading coefficient in the worst error relative to the reference dispersion. It removes the additive high-momentum offset at each fixed tolerance. It provides no uniform bound on the fourth derivative as tolerance decreases. The [signed extension](SPLIT-REVIEW.md) is a separate exploratory calculation.

## Sign change and regularity

Use the main proof's normalized units with masses $1\le u\le y=M/m$, radial speed $r<1$, $s=\sqrt{1-r^2}$, $d=\delta/m$, and $\varepsilon=d/(2\log y)$. Put $t=r^2s^2/\varepsilon$, $\psi(t)=\log(1+t)-t/(1+t)$ and $A=\varepsilon\psi(t)$. The lag is $us+A$. Direct differentiation gives

$$
A'=\frac{2r(1-2r^2)t}{(1+t)^2},\qquad
s^3 A''=\frac{2(1-6r^2)s^3t}{(1+t)^2}
       +\frac{4s(1-2r^2)^2t(1-t)}{(1+t)^3}.
$$

Thus $s A'/r\le 1/2$ by continuity at zero. For radial curvature the first term is at most 1/2. For the second, its positive part is at most $4t(1-t)_+/(1+t)^3<1/2$ because $1-5t+11t^2+t^3>0$ for $t\ge0$. Both eigenvalues of the lag Hessian are strictly negative where applicable. The gradient map is regular and the standard divergent slope at the speed boundary is preserved. The conventional rest inertia follows from $A=r^4/(2\varepsilon)+O(r^6)$ at fixed ε.

Let p denote the magnitude of the normalized momentum. At the maximum defining the energy write $p_r=ur/s=p+A'(r)$. The derivative of the reference lag factor $u/S_u(x)$ in momentum has magnitude $r(x)s(x)^2/u$ with $r(x)=x/S_u(x)$ and $s(x)=u/S_u(x)$.

- For $p_r\ge p$, $r(x)\le r$ on the interval between them. Also $r A'\le2\varepsilon$ since $(1-2r^2)/(1-r^2)\le1$ there.
- For $p_r\le p$, $s(x)\le s$ on that interval. Also $s^2 |A'|\le2\varepsilon$ since $(2r^2-1)/r\le1$ there.

Consequently $|s-u/S_u(p)|\le2\varepsilon/u$ everywhere, including zero and the sign reversal. Integrating the stationary mass derivative from 1 to y gives the uniform fixed-momentum gap error at most d. Since both branches share A, the common-velocity lag difference is exact. For any fixed nonzero finite momentum the reference optimizing speed lies strictly inside (0,1), so substituting it gives the same logarithmic lower term as the first witness in OPTIMAL.

## Large momentum and numerical review

At fixed ε and $r\to1$, $A=O(s^4/\varepsilon)$ and $A'=O(s^2/\varepsilon)$. The identity $E-p=us+A-(1-r)p$ together with $p=ur/s-A'$ gives $E-p\sim u^2/(2p)$. Hence $E^2-p^2\to u^2$. The limit in p precedes any change in ε.

The script checks the derivatives symbolically. It solves the stationary equation by Newton iteration in $w=r/s$ at 175 decimal digits. The shift is evaluated as
$$
E-S_u(p)=A-\frac{(ps-ur)^2}{S_u(p)+us+rp},
$$
avoiding subtraction of nearly equal energies. A ternary maximization without derivative inputs checks selected points. The `endpoint` column in [the output](endpoint_review.out) divides the light shift at $X=R/m$ by $d\log(1/d)/(2\log y)$. For $y=4/3$, $X=1$, this fraction rises from 0.57653 at $d=10^{-3}$ to 0.98724 at $d=10^{-100}$. A finite grid illustrates the proof without certifying a supremum.

From this directory with Python 3.12, mpmath 1.3 and SymPy 1.14, run `python -B endpoint_review.py`. The output also includes the exploratory controls explained in [the signed extension](SPLIT-REVIEW.md).
