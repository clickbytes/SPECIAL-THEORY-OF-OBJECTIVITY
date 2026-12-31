# R03F supplement · Stretching bonds versus repeating the cell

[Plan](STRETCH-PLAN.md) frozen at [1b862ba](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/1b862ba48b3243b91eee08d5dc0c0b8441dd92c7) · [Selected words](TUNED.md) · [Exact calculation](stretch_replay.py) · [Output](stretch_replay.out)

Consider the selected 18-link triple with arbitrary positive link compliances $x,y,z$. Leave the lattice spacing and site inertia at one. Replace **every link** by $m$ identical consecutive links, $m$ a positive integer. The number of sites and the physical length both multiply by $m$. Let $\Delta_j(m)$ be the coefficient of $\lambda^j$ in the transfer trace difference C minus A at $\lambda=\omega^2$. The numerical pattern at $m=2,3$ was known when this follow-up was proposed.

## A finite polynomial certificate

For one link of compliance $r$ the transfer matrix is

$$
T_r(\lambda)=I+N_r+\lambda L_r,\qquad
N_r=\begin{pmatrix}0&r\\0&0\end{pmatrix},\qquad
L_r=\begin{pmatrix}-r&0\\-1&0\end{pmatrix}.
$$

Expand $T_r^m$ as a sum of $\binom{m}{\ell}(N_r+\lambda L_r)^\ell$. In a product contributing to the trace at degree $j$, exactly $j$ factors are of type $L$. Two consecutive $N$ factors have zero product even when they come from different links. The trace is cyclic, and the trace of a single $N$ is zero. At most $j$ factors of type $N$ can contribute. Thus the product of the binomial coefficients has degree at most $2j$ in $m$. Each trace coefficient is a polynomial of degree at most $2j$, valid for every nonnegative integer $m$.

Compute the first five coefficients over the exact polynomial ring in $x,y,z$ and interpolate in $m$ on $0,\ldots,2j$. The zero point is the identity matrix and has no physical length. These are enough values by the degree proof. Let $Q=5x^2+7xy-5xz+5y^2-5yz-7z^2$. The [calculation](stretch_replay.out) gives

$$
\Delta_1(m)=\Delta_2(m)=\Delta_3(m)=0,\qquad
\Delta_4(m)=4m^8 Q^2.
$$

At fifth order pure scaling generally fails. The difference $\Delta_5(m)-m^{10}\Delta_5(1)$ contains the factor $m^8(m^2-1)Q$. The full cubic multiplier is in the output. Thus **on the non-uniform positive tuning curve** $Q=0$ the fifth coefficient remains the first split, with $\Delta_5(m)=m^{10}\Delta_5(1)$. No additional non-uniform equality follows from stretching.

## What is held fixed

Write $S=-T'_A(0)$ for the original cell trace slope magnitude. For any balanced word the slope magnitude equals the length in links times the sum of compliances. Therefore $S(m)=m^2S$. For either first splitting order $j=4$ or $5$, the leading coefficient $\Delta_j(m)/(2 S(m)^j)$ of the relative phase-speed difference in powers of the **entire new cell twist** is unchanged. This is a local expansion at zero twist for each fixed $m$.

If the entire original cell is instead **tiled** $m$ times, the new trace is $2\mathcal T_m(T/2)$ where $\mathcal T_m$ is the Chebyshev polynomial of the first kind. The derivative of this map at $T=2$ is $m^2$, as follows by expanding $2\cos(m\theta)$ and $2\cos\theta$ near zero. The first nonzero trace difference is multiplied by $m^2$ and the leading relative speed coefficient by $m^{2-2j}$ at fixed total twist. This is ordinary folding. At fixed physical wave number $k=\theta/(18m)$ the extra powers from $\theta$ restore the original tiled dispersion near zero. For stretched links the corresponding leading coefficient in $k$ instead acquires $m^{2j-2}$. There is no uniform large-$m$ limit established here.

Run `python3 -B stretch_replay.py` with `tuned_replay.py`, `bands_replay.py` and `low_replay.py` in the same folder (SymPy 1.14.0, mpmath 1.3.0). The first attempt failed on an empty product at interpolation order zero, where a Python integer lacked a symbolic substitution method. Replacing the identity by SymPy's exact one fixed the check. Direct symbolic multiplication at the unused value $m=13$ agreed. Rational replays at both parameter triples agreed. Subsequent divisibility assertions preserved the output.
