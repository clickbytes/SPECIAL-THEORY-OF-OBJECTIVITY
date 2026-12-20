# Irregular graph trace-return extension (synthetic only)

For a nonregular graph, `P=D^-1A` is similar to `S=D^-1/2 A D^-1/2`, so `diag(S^t)=diag(P^t)`. The uniform-source mean return is `trace(S^t)/N`; the stationary-weighted mean return is `trace(diag(pi) S^t)`, where `pi_i=d_i/(2M)`. Rademacher trace probes estimate both from the same sparse matvec sequence.

Exact references use complete binary-tree depth orbits: one representative source per depth, weighted by the exact number of vertices and by stationary mass. The common fit mask requires both exact return curves `>=10/N` at protocol times `t>=8`. Probe-bootstrap intervals are conditional on the fixture and are descriptive, not familywise.

| Graph | N | Exact uniform ds | Exact stationary ds | Probes | Uniform ds estimate / CI | 5% finite-reference mass | Uniform RMSE | ≤10% curve mass | Stationary ds estimate / CI | 5% finite-reference mass | Stationary RMSE | ≤10% curve mass | Matvecs | Seconds |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| binary_tree_depth6 | 127 | 1.2575334758019965 | 1.1925720436736917 | 32 | 1.33098 [1.24525,1.42833] | 0.4055 | 0.0702 | 0.831 | 1.26538 [1.1801,1.35959] | 0.3875 | 0.0738 | 0.798 | 16384 | 0.049 |
| binary_tree_depth6 | 127 | 1.2575334758019965 | 1.1925720436736917 | 128 | 1.27527 [1.23791,1.31366] | 0.9885 | 0.0045 | 1.000 | 1.22278 [1.1824,1.26506] | 0.9255 | 0.0113 | 1.000 | 65536 | 0.207 |
| binary_tree_depth12 | 8191 | 1.5346074844275244 | 1.4959440408635938 | 32 | 1.54637 [1.52785,1.56789] | 1.0 | 0.0106 | 1.000 | 1.50382 [1.48362,1.52713] | 1.0 | 0.0069 | 1.000 | 16384 | 0.310 |
| binary_tree_depth12 | 8191 | 1.5346074844275244 | 1.4959440408635938 | 128 | 1.52985 [1.52135,1.53806] | 1.0 | 0.0092 | 1.000 | 1.49127 [1.48235,1.50005] | 1.0 | 0.0093 | 1.000 | 65536 | 1.240 |

## Resolution and cost

The 5% column measures agreement with the exact finite-window slope on the same mask; it is not a continuum-dimension test. Finite binary trees do not supply a power-law dimension ground truth. The 10% column is the fraction of probe-bootstrap curves with same-mask relative RMSE≤10%. The result JSON preserves both exact references, same-mask curves, probe standard errors and bootstrap uncertainty. Compare 32 vs 128 probes to see precision and roughly linear per-probe cost. The previous regular-cycle/torus return failure remains in its original artifacts and is hash-linked in the JSON.
