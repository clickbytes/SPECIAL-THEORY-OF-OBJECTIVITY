# Independent quantum-agent review of MG2-02

**DERIVED / REPRODUCED.** The following independent electrical and Gaussian calculation reproduces the local analytic result. The quantum-agent calculation of classical populations in [MG2-04](../MG2-04/READOUT.md) independently constructs all graph and internal spin energies, and gives the same four main-parameter class probabilities.

For D, the terminal path consists of a unit edge, two length-two routes in parallel and a unit edge. The total resistance is 1+(2||2)+1=3. For T the triangle and its attaching edge carry no terminal-driven current, leaving two unit edges in series and resistance 2.

Using internal vertex order (2,3,4,5), the D Dirichlet block is

```
 3 -1 -1  0
-1  2  0 -1
-1  0  2 -1
 0 -1 -1  3
```

Eliminating vertices 3 and 4 contributes determinant 4 and leaves a 2-by-2 Schur block with diagonal 2 and off-diagonal -1, determinant 3. Thus det(B_D)=12.

For T the internal block is

```
 3 -1  0  0
-1  3 -1 -1
 0 -1  2 -1
 0 -1 -1  2
```

Eliminating vertices 4 and 5 contributes determinant 3 and leaves a reduced block with diagonal entries 3,1 and off-diagonal -1, determinant 2. Thus det(B_T)=6. Both elimination pivots and reduced blocks are positive, establishing positive definiteness.

The Gaussian stationary configuration has energy (Delta phi)^T K(Delta phi)/(2R), independently of the internal fluctuations. The fluctuation integral over each scalar sector carries det(B)^(-1/2), so for two sectors the graph-dependent prefactor ratio is det(B_T)/det(B_D)=1/2. The remaining beta and K factors cancel. Taking the ratio gives -log 2 + beta (Delta phi)^T K(Delta phi)/12, as stated. At beta=0 the continuous integral diverges, while the formula has a finite limiting ratio as beta approaches zero from above. The discrete beta=0 case is exactly normalizable.

The discrete contraction is also consistent: for D each independent two-edge branch contributes W²_uv, whereas the T triangle contributes W³_vv and the dangling attachment contributes W_uv. These contractions count each labelled internal assignment exactly once. The lambda=0 factorization follows by factoring all edge weights and independently summing over the s and t assignments. Both sector flips preserve squared differences. The D and T labelled-realization multiplicities used in MG2-04 are equal (12), so comparing the class populations at zero evolution time reproduces the MG2-02 equal-prior normalization.

| Terminal disagreement | MG2-02 P(D) | MG2-04 initial P(D) |
|---|---:|---:|
| neither | 0.4561230991 | 0.456123099123 |
| t only | 0.4558990803 | 0.4558990803 |
| s only | 0.5207219572 | 0.5207219572 |
| both | 0.5466761836 | 0.5466761836 |

These checks support the local matter-dependent selection law. They do not establish geometry improvement on larger graphs; the G2 comparison belongs to MG2-03.
