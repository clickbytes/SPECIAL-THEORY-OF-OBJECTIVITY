# R03F · A fine tuning delays the split by one order

[Exploratory worksheet, archived after the calculation](TUNED-PLAN.md) · [Scope](RARE-PLAN.md) · [Symbolic certificate](tuned_replay.py) · [Run](tuned_replay.out) · [Original compliance test](low_replay.py) · [All-band checks](bands_replay.py)

**Conditional result for the first selected 18-link triple.** Every non-uniform positive choice of the three bond compliances splits the transfer polynomials of these fields. The first difference normally appears at the fourth power of squared frequency. There is a curve of positive, pairwise distinct compliances where it appears at the fifth power. This curve was studied after inspecting the fourth-order witness. It changes neither the original stiffnesses nor the count of 540. The result is a statement about one lattice motif. It is not a classification of all 18-link motifs or a hypothesis about physical clocks.

## Selected fields and trace convention

| Field | Word |
|---|---|
| A | 001120210212001122 |
| B | 212001122001120210 |
| C | 120212001120212001 |

B is A rotated by nine links. C repeats a nine-link word twice. Use positive compliances $(x,y,z)$, the reciprocals of the stiffnesses indexed by digits 0, 1, 2. Denote the one-period transfer trace by $T_W(\lambda)$ for $\lambda=\omega^2$ in lattice units with unit inertia. Both $T_W(0)=2$ and $T_W(\lambda)=2\cos\theta$ on a Bloch mode use the full 18-link twist $\theta$, even for C. The original enumeration scales each compliance by 100 and evaluates at $\lambda/100$.

Let $\Delta_j=[\lambda^j](T_C-T_A)$. For any cycle of $n\ge3$ sites with link stiffnesses $g_i$ and periodic stiffness matrix $L$,

$$
T_W(\lambda)=2+\frac{\det(L-\lambda I)}{\prod_i g_i}.
$$

Indeed the two oriented cycles in the determinant are the only terms affected by a boundary twist. The twisted determinant changes by $2(1-\cos\theta)\prod_i g_i$. At generic $\lambda$ the transfer eigenvalues are reciprocal, so a quasi-periodic solution gives their sum as the trace. Equivalently one can impose a nonzero complex boundary multiplier instead of a phase, solving for its sum with its reciprocal. The polynomial identity follows.

To compute the coefficient of order $j\ge1$, cut $j$ bonds. Weight each set of cuts by the product of its removed compliances and the product of the lengths of the resulting components, measured in vertices. Sum these weights and multiply by $(-1)^j$. This follows by expanding the determinant into principal minors. Applying Cauchy–Binet to the weighted incidence matrix, a forest contributes once for each choice of a root per component. The product of kept stiffnesses becomes the product of removed compliances upon division by $\prod_i g_i$. This also explains why the [independent census](forest_replay.cpp) can use unnormalised positive forest coefficients when counting the first difference between balanced words.

## Exact classification on the positive cone

The first three differences vanish as polynomials in $x,y,z$. The fourth is

$$
\Delta_4=4(5x^2+7xy-5xz+5y^2-5yz-7z^2)^2.
$$

Every coefficient of degree $j$ is homogeneous of degree $j$ in the compliances. Divide by the third compliance and reuse $x,y$ for the resulting ratios, so $z=1$. If $x=1$ the parenthesis factors as $(y-1)(5y+7)$. Positivity leaves only the uniform point. Otherwise parametrize the line through $(1,1)$ by $x=1+t$, $y=1+ut$. The parenthesis becomes

$$
t[12(1+u)+D t],\qquad D=5u^2+7u+5>0.
$$

On the second intersection $t=-12(1+u)/D$ the ratios are $x=(5u^2-5u-7)/D$ and $y=(-7u^2-5u+5)/D$. Simultaneous positivity is exactly

$$
\frac{-5-\sqrt{165}}{14}<u<\frac{5-\sqrt{165}}{10}.
$$

The cut-set formula now gives the identity

$$
\Delta_5=\frac{2985984\,u^2(u-1)^2(u+1)^2(u^2-u+1)}{D^5}.
$$

The interval excludes 0 and 1, and $u^2-u+1$ is strictly positive. Its only remaining zero is $u=-1$, which returns the uniform point. For non-uniform positive compliances the first splitting order therefore cannot exceed five for this triple. No open region of equality is obtained. Zero or infinite stiffness lies outside the proof.

## What the long waves see

Write $S=-T'_A(0)=-T'_C(0)=18\cdot6(x+y+z)>0$. The lowest branch has $\lambda=\theta^2/S+O(\theta^4)$. If $j$ is the first nonzero trace difference, inversion at the simple root gives $\lambda_C-\lambda_A=\Delta_j\theta^{2j}/S^{j+1}+O(\theta^{2j+2})$. At the same nonzero wave number the phase-speed ratio is consequently

$$
\frac{v_C}{v_A}-1=\frac{\Delta_j}{2S^j}\theta^{2j-2}+O(\theta^{2j}).
$$

This ratio is invariant under a common rescaling of the compliances. It refers to phase speed on the lowest band only. It is neither the group velocity nor a comparison of all bands.

| Compliances | First coefficient difference | Leading power | Relative speed shift at 0.1 rad | At 0.01 rad |
|---|---:|---:|---:|---:|
| $(1,1/4,1/25)$ | $4625768169/25000000$ | 6 | $2.45901712\cdot10^{-13}$ | $2.45564741\cdot10^{-19}$ |
| $(31/19,23/95,1)$ | $1183632113664/309512375$ | 8 | $6.65014336\cdot10^{-18}$ | $6.64050488\cdot10^{-26}$ |

The second row corresponds to $u=-6/5$. Both rows retain three independent acoustic fields and identical limiting speed **within** a row. The rational example has different microscopic parameters. The tabulated shifts are direct high-precision eigenvalue evaluations, with the asymptotic comparison in [the original run](low_replay.out) and [the tuned run](tuned_replay.out). For the first row at 0.1 rad the lowest squared-frequency shift is about $3.53\cdot10^{-17}$ while one higher ordered eigenvalue differs by more than 22 in the same units. The [full branch replay](bands_replay.out) covers both 0.1 and 1 rad at the original parameters for sizes 6, 9 and 18.

## Reproduction and limits

Use Python 3.12.16 with SymPy 1.14.0 and mpmath 1.3.0, assertions active. The first enumeration below uses GNU C++ 14.2.0. All runs are deterministic.

~~~sh
g++ -Wall -Wextra -O3 -std=c++20 forest_replay.cpp -o forest_replay
./forest_replay
python3 -B bands_replay.py
python3 -B low_replay.py
python3 -B tuned_replay.py
~~~

The [forest enumeration](forest_replay.out) covers sizes 3, 6, 9 and 12 only. It enumerates ordered columns without quotienting by rotations, reflections or channels. It was implemented from the initial plans before that reviewer inspected the first enumeration code or tallies. With $n\le12$ each kept-weight product is at most $100^4$, the product of positive component sizes at most $3^4$ and there are at most $2^{12}$ cut sets. Their product fits in signed 64 bits. The later spectral checks use preselected words and are retrospective. At 110 decimal digits the 198 eigenpairs checked against the determinant, matrix trace and mode equation had absolute residuals below $10^{-65}$. The 100-digit small-twist evaluations illustrate the exact expansion. Finite precision alone does not establish a polynomial identity or the absence of further parameter surfaces elsewhere.
