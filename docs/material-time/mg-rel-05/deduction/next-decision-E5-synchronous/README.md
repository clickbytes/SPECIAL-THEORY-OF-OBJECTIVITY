# Exact global geometry counterexample for matched synchronous A/B

**MG5-E5-DEV-20261221-02. Analytic global scaling counterexample with 24 finite numerical controls.** Training grammar B's type-1 motif has terminal path length 3 and resistance 11/4, while A's D motif has length 4 and resistance 3. Shared T has length and resistance 2. On exactly matched homogeneous synchronous type words with limiting type-1 fraction p>0, the entire degree histogram, N, M and type word agree, but A and B have provably different global diameter and inverse normalized-gap exponents.

The [proof](PROOF.md) extends the prior TD result to the second motif of training B. All motifs are connected with terminal degree1 and internal degrees 2,2,3,3. Their terminal distances and resistances multiply under a homogeneous synchronous word, and each motif has L,R≥2 and terminal-lead harmonic drop at most one half. This preserves the prior uniform bounds for g≥2:

\[
L\leq D\leq10L,\qquad
(72MR)^{-1}\leq\lambda_2\leq144/(MR).
\]

Hence the inverse-gap exponent with respect to M differs by p log(12/11)/log6 = .04856197 p, and the diameter exponent differs by p log(4/3)/log6 = .16055842 p. At p=1 the fixed-composition q=1 synchronous D-root boundary gives:

| Training motif | Terminal L factor | Terminal R factor | Global diameter exponent | Global inverse-gap exponent |
|---|---:|---:|---:|---:|
| Shared T | 2 | 2 | .38685281 | 1.38685281 |
| A type1 | 4 | 3 | .77370561 | 1.61314719 |
| B type1 | 3 | 11/4 | .61314719 | 1.56458522 |

The mathematical exponent differences are exact, even though empirical 5% tolerance is a separate question.

## Finite independent checks

The [prospective control](PROTOCOL.md) was frozen at f0975ae7f3 and 7f8cfe1a86 before numerical evaluation. [verify.py](verify.py) solves each unit motif with an exact rational grounded elimination. It builds pure T, pure type1 and alternating TDTD words through g4 for A and B, checks every prefix degree histogram across rules, independently obtains exact shortest path/diameter by sparse batched BFS, terminal resistance by sparse grounded solve, and numerical first positive normalized gap. All 24 graphs pass exact predicted distances, resistance agreement, and diameter/gap bounds. At g4, N=1,038 and M=1,296 in every row.

| Grammar / word | Terminal distance | Diameter | Terminal resistance | Numerical gap |
|---|---:|---:|---:|---:|
| A TTTT | 16 | 58 | 16 | .0001378243 |
| B TTTT | 16 | 58 | 16 | .0001378243 |
| A DDDD | 256 | 256 | 81 | .0000774874 |
| B DDDD | 81 | 81 | 57.19140625 | .0001181253 |
| A TDTD | 64 | 124 | 36 | .0000698311 |
| B TDTD | 36 | 82 | 30.25 | .0000822546 |

These finite checks support the exact analytical construction but do not extrapolate independently from numerical slopes. The proof gives the global asymptotic result. [Full numerical controls](results.json) and [evidence manifest](SHA256SUMS) are retained.

The result delimits global diameter/gap universality across the named synchronous class, despite identical local degree constraints and type counts. Registered H4 independently measures local dH, ds and dw in fixed pre-saturation windows, and [the asynchronous training study](../next-decision-E5-impulse/README.md) addresses a narrower setting. No implication about those local exponents, arbitrary asynchronous growth, criticality or physical scaling follows solely from this theorem. Grammar C remains blind.

Reproduce with one BLAS thread and 3 GiB VM using `python verify.py` from this directory. The numerical controls take approximately one second, and only n≤256 is diagonalized densely. For a non-overwriting replay, copy verify.py to a temporary sibling folder under deduction, run and compare results.json. All original native files remain unchanged.
