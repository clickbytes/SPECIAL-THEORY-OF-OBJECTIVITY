# Addendum: spectral mechanism cannot uniquely select relational geometry

Frozen 2026-12-18, before execution. Analytic counterexample with small exact graphs.

K1. Build on vertices Z4 x Z4:
- rook graph: connect if one coordinate equal and the other unequal;
- Shrikhande graph: Cayley differences ±(1,0), ±(0,1), ±(1,1).
Both are strongly regular (16,6,2,2). Verify using exact integer adjacency multiplication, eigenvalues (6 multiplicity 1, 2 multiplicity 6, -2 multiplicity 9), and count 4-cliques by enumeration (rook 8, Shrikhande 0). The distinct clique counts establish nonisomorphism without needing a graph matching package. Then take the Cartesian product with cycles C_n for n={5,8,16}, yielding connected degree-8 cospectral nonisomorphic graphs; all 4-cliques lie within factor layers. Check exact degree and clique counts, Laplacian eigenvalues to 1e-10 (using actual matrix). Record gaps and f at beta={0.05,0.1,0.14} using same spectral function as G2 with tolerance 1e-10. Product spectra are sums, so any scalar observable of Laplacian eigenvalues alone agrees for the pair, for each n, including heat trace and large-N scalar saddle.

K2. State limitation precisely: this does not exclude full off-diagonal correlation matrices, local higher-point functions, marked graph geometry, gauge/connection holonomies, or independent graph action; those can in principle distinguish graphs. It excludes unique reconstruction from spectral invariants and normalized scalar gap alone. No inference about actual spacetime or theory change.
