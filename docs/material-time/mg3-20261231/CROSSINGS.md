# R03F supplement · The shared roots lie in gaps

[Plan](CROSSINGS-PLAN.md) frozen at [37c90fc](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/37c90fc33c2912d17ad8a0e655dedcd6558ab5b0) · [Selected words and definitions](TUNED.md) · [Certificate](crossings.py) · [Full factorization and root list](crossings.out)

**For both tested compliance triples, no positive squared frequency is shared by A and C at the same real Bloch twist.** This includes all bands and their endpoints. B is a rotation of A and is isospectral to it at each twist. All three fields meet at zero frequency and zero twist modulo $2\pi$. Their equal limiting acoustic speeds coexist with a nonzero finite-wavelength split.

## Why a trace intersection need not be a band crossing

For the selected 18-link lattice, a common squared frequency $\lambda=\omega^2>0$ at the same cell twist $\theta$ requires

$$
T_A(\lambda)=T_C(\lambda)=2\cos\theta.
$$

First find the roots of $T_C-T_A$ and then check the common trace against $[-2,2]$. If it is outside this interval, a real Bloch twist is impossible. In this example C repeats one nine-link word twice. Since the transfer matrix of that word has determinant one, $T_C=T_9^2-2\ge-2$ at real $\lambda$. An out-of-band trace intersection must therefore lie above $+2$.

## Rational certificate

Write $T_C-T_A=c\lambda^j P(\lambda)$ with $P(0)\ne0$. At the two fixed rational input triples the [output](crossings.out) gives every coefficient of $P$, the scalar $c$ and all positive real roots, printed as decimals for readability.

| Compliances | $j$ | Degree of $P$ | Positive real roots | Non-real roots | Smallest common trace at a positive root |
|---|---:|---:|---:|---:|---:|
| $(1,1/4,1/25)$ | 4 | 12 | 10 | 2 | $2.047713079265929$ |
| $(31/19,23/95,1)$ | 5 | 11 | 9 | 2 | $2.012453781326823$ |

There are no negative real roots of either residual polynomial and each real root is simple. The computation isolates all real roots using rational endpoints no further apart than $10^{-90}$ and checks their number with a separate real-root count. Horner evaluation with exact interval products encloses $T_A$ on each isolating interval. The certified lower bounds on the distance above 2 at every positive root are $0.0477130791$ and $0.0124537812$, respectively. Both polynomial gcds $\gcd(P,T_A^2-4)$ are 1. Thus even a root at a band edge is excluded. No in-band root remained for an eigenvalue cross-check. The printed approximations do not determine the decisions.

These margins are **trace distances at the roots**, not lower bounds on frequency differences. The latter can approach zero on the acoustic branch. This check is for two specified compliance triples only. A mode at a different twist, a different word or a different compliance triple is a separate question.

## Replay

Run `python3 -B crossings.py` alongside `tuned_replay.py`, `low_replay.py` and `bands_replay.py` with Python 3.12.16, SymPy 1.14.0 and mpmath 1.3.0. The suite uses exact arithmetic for all decisions. The first run completed with no unresolved cases. Additional assertions then fixed the reported counts for regression. The repeated output was byte-identical.
