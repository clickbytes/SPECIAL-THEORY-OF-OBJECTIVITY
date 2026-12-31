# R05D · Two signed families compatible with the same reference record

31 December 2026 · **Exploratory extension after the main derivation.** [Error bound](OPTIMAL.md) · [Endpoint review](ENDPOINT-REVIEW.md) · [Calculation](endpoint_review.py) · [Results](endpoint_review.out)

## What is being estimated?

Fix $0<m<M$, a finite $R>0$ and the convex calibrated class of [STABILITY](STABILITY.md). The reference data give the conventional energy difference at equal momentum and the conventional stationary lag difference at equal velocity. Allow separate deterministic uniform errors $\delta_E,\delta_F\ge0$ with $\delta=\delta_E+\delta_F>0$. They may be partitioned in any way, including placing the entire error on just one channel. We construct alternatives satisfying those tolerances even when both sets of data cover their entire domains.

Let $\mathcal H$ contain the light energy curves on the momentum ball compatible with **that one observed reference record**. Use uniform distance there. Define

$$
B=\sup_{E\in\mathcal H}\|E-S_m\|_\infty,\quad
D=\sup_{E,G\in\mathcal H}\|E-G\|_\infty,\quad
r_*=\inf_f\sup_{E\in\mathcal H}\|E-f\|_\infty.
$$

B measures the worst error of using the reference. D is the diameter of the compatible set. The conditional minimax radius $r_*$ is the smallest worst error of one reported curve f for these data. It is not a risk averaged over noise, nor a supremum over all possible observed records.

Put $J=\delta\log(m/\delta)/(2\log(M/m))$. We obtain, uniformly in the allocation of δ for fixed masses and radius,

$$
B=J+O(\delta),\qquad D=2J+O(\delta),\qquad r_*=J+O(\delta).
$$

The reference is admissible, so $D/2\le r_*\le B$ even if f must itself be admissible. The upper proof of OPTIMAL already gives $B\le J+O(\delta)$. The following lower construction uses opposite signs. It preserves the asymptotic mass shell at large momentum and conventional rest inertia.

## 1. Start with two signs and an exact velocity difference

Normalize energies and momentum times c by m. Write $y=M/m$, $d=\delta/m$, $\varepsilon=d/(2\log y)$, $L=32y$, $a=1/(2L)$, $r=|\beta|$ and $s=\sqrt{1-r^2}$. For either sign $\sigma\in\{-1,1\}$ set

$$
t=\frac{r^2s^2}{\varepsilon L},\qquad
A(r)=\varepsilon\left[\log(1+t)-\frac{t}{1+t}\right],\qquad
F_u=us+\sigma A,\quad 1\le u\le y .
$$

Write $E_u(p)=\sup_{0\le r<1}(F_u(r)+pr)$ for radial momentum p and $h_u=E_u-S_u$. All functions below refer to one choice of sign at a time. The lag difference is exact. The derivative formulas of [the endpoint review](ENDPOINT-REVIEW.md) have a common extra factor $1/L$ at this new t. In particular

$$
|sA'/r|\le a,\qquad |s^3 A''|\le7a.
$$

Indeed $2|1-6r^2|t/(1+t)^2\le5/2$ and $4t|1-t|/(1+t)^3\le1$. Thus either sign gives a strictly concave lag, with smooth strictly convex energy, zero rest momentum and conventional rest inertia. The high-momentum check of the endpoint review applies to either sign. Although A can enter with a minus sign, $E_u(p)>p$ at each finite p since the unique maximizing speed is interior and the boundary value of $F_u(r)+pr$ as $r\to1$ is p.

## 2. Bound the fixed-momentum gap for both signs

Take $p>0$ and let r maximize the energy. Write $p_r=ur/s$ and
$$
z=\frac{\sigma s A'}{ur},\qquad p=(1-z)p_r,\qquad
|z|\le\frac{2t}{L(1+t)^2}\le\min\{a,1/(1+t)\}.
$$

For $w=x/p_r>0$, the ratio $r(x)s(x)^2/(rs^2)=w(1-r^2+w^2r^2)^{-3/2}$ is at most $\max(w,w^{-2})$. For x between $p_r$ and p the reference quantity $r(x)s(x)^2$ is at most $r s^2/(1-|z|)^2$. For $x\le p_r$ this follows from $r(x)\le r$ and $s(x)/s\le 1/(1-|z|)$. For $x\ge p_r$ use $r(x)/r\le1+|z|$ and $s(x)\le s$. Consequently

$$
\left|\frac{\partial h_u}{\partial u}\right|
=|s-u/S_u(p)|
\le\frac{r s^2|A'|}{u(1-|z|)^2}
\le\frac{2\varepsilon}{u}
\frac{[t/(1+t)]^2}{(1-|z|)^2}\le\frac{2\varepsilon}{u}.
$$

The penultimate step uses $r s^2|A'|=2\varepsilon |1-2r^2|[t/(1+t)]^2$. At zero the result holds by continuity. Integrating along the auxiliary mass family yields $\|h_y-h_1\|_\infty\le d$ globally. This interpolation is a construction of alternatives, not an inference from two measured levels.

## 3. Transfer any part of the budget to the velocity channel

Let $q=\delta_E/\delta$. Leave $E_1$ unchanged and replace the heavy branch by
$$
E_y^*=S_y+q h_y+(1-q)h_1.
$$

The new energy gap error is at most $qd$. The uniform change to the heavy energy is at most $(1-q)d$ on **all** momenta. Minimizing $E_y^*(P)-\beta\cdot P$ therefore changes its lag by at most $(1-q)d$ at every subluminal velocity. These are precisely the separate budgets in normalized units.

**Admissibility of the replacement needs proof.** Write $s_0=1/S_1(p)$ for the light reference lag factor. Stationarity gives $s/s_0=\sqrt{1-r^2+(1-z)^2 r^2}\in[1-a,1+a]$. The light radial curvature is $E_1''=s^3/(1-\sigma s^3 A'')$. Since $a<1/64$,

$$
\frac{|h_1''|}{S_1''}\le
\frac{(1+a)^3-1+7a}{1-7a}<13a.
$$

Here $S_1''/S_y''\le y$. Thus $|h_1''|/S_y''<13/64$ and $S_y+h_1$ has positive radial curvature. Its zero radial derivative at rest gives strictly positive transverse curvature away from zero. The same holds for the convex combination $E_y^*$. Rest values and inertias are unchanged. Each radial derivative approaches one at infinity, so strict convexity gives the full open velocity ball and no superluminal speeds. The high-momentum excess over the reference is $o(1/p)$ for both h functions at fixed d, so $(E_y^*)^2-p^2\to y^2$. This also ensures $E_y^*>p$ at finite p. The construction works in every fixed finite dimension.

## 4. Separation and conclusion

At a fixed $0<p\le R/m$ let $r_0=p/S_1(p)$ and let r maximize the light energy. Then
$$
\sigma A(r_0)\le h_1(p)\le \sigma A(r).
$$
The lower bound tests the reference speed. The upper bound replaces the unperturbed objective by its maximum. The bound on z keeps r in a compact subinterval of (0,1) independent of d at this fixed p. In particular $t\to\infty$, so $z\to0$ and $r\to r_0$ for both signs. On that interval $A=\varepsilon\log(1/\varepsilon)+O(\varepsilon)$ uniformly. The light shifts at p therefore have opposite signs and magnitudes $J/m+O(d)$. Changing the heavy branch never changed these shifts. Restoring units, the two light predictions differ by $2J+O(\delta)$ at this point. Together with the upper bound this proves the three claims. Since the fixed-P gap changes by at most $\delta_E$, the same leading terms hold for the heavy projection and for the pair under the maximum of the two uniform norms.

These examples vary with the tolerance. Their quartic lag coefficient is $\sigma/(2\varepsilon L^2)$, which is not bounded uniformly as d tends to zero. A class with independently bounded higher derivatives, prescribed interactions or additional composition relations may have a smaller radius.

## Numerical controls and limits

[The script](endpoint_review.py) uses 175 decimal digits. For three fixed mass and radius choices and six values of d down to $10^{-100}$, it tests both signs, a one-sided endpoint witness, small momentum, the tested radius and larger momentum. The [output](endpoint_review.out) gives light shifts for both signs in units of J, their half-distance in the same units, and the maximum sampled original absolute gap error divided by d. At y = 4/3, p = 1 the two shifts are exactly opposite since the reference speed is at the stationary point of A. At y = 2, p = 1/2 their magnitudes need not be equal.

The script tests q = 0, 0.4 and 1. It also recomputes 162 heavy lag minima after blending by solving the stationary equation. The inequalities in the proof, rather than the finite sampling, cover all q and p. The first implementation formed the blend as $h_1+q(h_y-h_1)$, which failed an exact zero-tolerance subtraction at q = 1 due to roundoff. Using the displayed convex combination restores the exact endpoints. A [preliminary run](endpoint_pilot.out) used a growing L and a smaller ε before the fixed-L bound in Section 2 was derived. It is retained for comparison, outside the analytical argument.

~~~sh
python -B endpoint_review.py
python -B endpoint_review.py --pilot
~~~
