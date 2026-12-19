# MG2-02 — Exact local matter and relation coupling

**COMPUTED / DERIVED.** Models MG2-SPIN-LOCAL and MG2-GAUSSIAN-LOCAL descend from the MG06 D/T restricted graph grammar. The model fixes terminal matter, gives both gadgets equal prior probability, and assumes a dimensionless Gibbs law. There is no physical time or geometry calibration.

## Discrete model

Represent a pair of Ising spins by one of four labels. With the prescribed couplings its edge energy is 2 for an isolated s-disagreement, 8 for an isolated t-disagreement, and 10+lambda when both disagree. This follows directly by substituting the squared spin differences into the protocol energy.

Let W be the four-by-four matrix of edge Boltzmann weights. Summing over the interior gadget vertices yields independently of full enumeration

\[
Z_D(a,b)=\sum_{u,v}W_{au}(W^2_{uv})^2W_{vb},
\qquad
Z_T(a,b)=\sum_{u,v}W_{au}W_{ub}W_{uv}(W^3)_{vv},
\]

where the superscripts on W denote matrix powers. The diamond contains two two-edge interior routes. The triangle of T contributes the closed three-edge walk at its attachment vertex. At lambda=0 the edge weight factors over the two sectors, so the complete sum factors over their independent interior spin assignments.

All 96 combinations of temperature, interaction and terminal state were evaluated, with 256 interior states per gadget. All controls passed. Maximum normalization error was 6.66e-16, maximum relative error against the independent contraction 6.25e-16, and maximum independent sector factorization error 5.14e-16. Internal label permutations preserved the sorted energy lists exactly. Spin flips and terminal swaps preserved partition functions within 6.20e-16. Beta=0 returned P(D)=0.5 exactly.

At beta=0.5 and lambda=1, the four spin-flip equivalence classes give:

| Terminal disagreement | Z_D | Z_T | P(D) |
| --- | ---: | ---: | ---: |
| Neither | 1.8634058904 | 2.2219076883 | 0.4561230991 |
| t only | 0.0649785307 | 0.0775497908 | 0.4558990803 |
| s only | 1.5642617067 | 1.4397631572 | 0.5207219572 |
| Both | 0.0510781793 | 0.0423558879 | 0.5466761836 |

Thus the local selection law depends on terminal matter. This establishes the proposed local mechanism conditional on its Gibbs and equal-prior assumptions. Whether the effect changes large-scale organization beyond the mixture of gadgets remains OPEN and is the subject of MG2-03.

## Gaussian alternative

Construct the unit-weight graph Laplacian L from the incidence matrix. Let B be its interior Dirichlet block and S its terminal Schur complement. Integrating four two-component fields produces the factor

\[
Z_X=\frac{(2\pi)^4}{\sqrt{\det(\beta B_X\otimes K)}}\,
\exp[-\beta\Delta\phi^T K\Delta\phi/(2R_X)].
\]

The Schur complement has diagonal entries 1/R and off-diagonal entries -1/R. The computed determinants are 12 and 6, and the resistances are 3 and 2, respectively. All Dirichlet eigenvalues are positive. Since the determinant of the Kronecker product is det(B)^2 det(K)^4 beta^8, the ratio of Gaussian prefactors is 1/2. Substitution of the two resistances gives the predicted log ratio -log(2)+beta times the quadratic terminal difference divided by 12. The independent computation verified the expression at both positive temperatures and all five tested differences within 1e-12.

This is an exact finite-gadget model with distinct energy and entropy contributions. It gives a second representation of local matter-dependent topology preference. It provides no evidence yet for robust extended geometry.

## Reproduction and scope

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py` from this directory. [results.json](results.json) contains all 96 rows, numerical errors, Gaussian matrices, source hashes and runtime. [run.py](run.py) exports `partition(beta, lam, a, b)`, `STATES`, `INTERNAL` and `edge_energy(lam)` for the growth model. Labels use lexicographic spin order (-1,-1), (-1,+1), (+1,-1), (+1,+1). The gadget order is D,T. The enumeration is deterministic and has no sampling error.

The numerical contraction is an independent algebraic representation implemented by the same author. The coordinator independently reproduced all partition functions and the Gaussian network identities. See [REVIEW.md](REVIEW.md).
