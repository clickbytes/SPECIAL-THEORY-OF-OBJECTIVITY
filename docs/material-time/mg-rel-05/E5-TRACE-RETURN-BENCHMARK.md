# Synthetic trace-probe return estimator benchmark

This is an analysis-only alternative to sampled walk endpoints. For symmetric normalized adjacency `S=D^-1/2 A D^-1/2`, Hutchinson’s estimator `zᵀSᵗz/N` is unbiased for `trace(Sᵗ)/N`, which equals the source-uniform return mean of the row-normalized walk matrix. It uses sparse matvecs and the frozen spectral return window `t>=8, P>=10/N`.

Eight-source history/bootstrap uncertainty is not used. Instead, probe-level bootstrap resampling estimates Monte Carlo precision conditional on each exact synthetic graph. Tests cover 32 and 128 Rademacher probes; no campaign files or outcomes were read.

| Graph | Exact finite-window ds | Probes | ds mean | 95% probe-bootstrap interval | Bootstrap mass within 5% | Return relative RMSE | Bootstrap mass RMSE≤10% | Matvecs | Seconds |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| cycle_N4096 | 0.987761 | 32 | 0.981134 | [0.966126, 0.996711] | 1.000 | 0.0044 | 1.000 | 16384 | 0.161 |
| cycle_N4096 | 0.987761 | 128 | 0.983519 | [0.975889, 0.991146] | 1.000 | 0.0049 | 1.000 | 65536 | 0.694 |
| torus_128x128 | 1.97552 | 32 | 1.98637 | [1.94474, 2.02851] | 1.000 | 0.0137 | 1.000 | 16384 | 0.942 |
| torus_128x128 | 1.97552 | 128 | 1.98691 | [1.97048, 2.00334] | 1.000 | 0.0125 | 1.000 | 65536 | 3.690 |
| torus_256x256 | 1.97552 | 32 | 1.97994 | [1.96202, 1.99724] | 1.000 | 0.0032 | 1.000 | 16384 | 4.374 |
| torus_256x256 | 1.97552 | 128 | 1.97632 | [1.96749, 1.98571] | 1.000 | 0.0016 | 1.000 | 65536 | 17.919 |

## Comparison with the retained walk-estimator failure

The previous `scaling._walk` benchmark remains unchanged and is archived in `e5-stochastic-resolution.json`. Its 32×32 endpoint sampling had cycle return relative RMSE mean .1078 with 4/8 replicates below 10%, and torus512 return RMSE mean .3466 with 0/8 below 10%. The new trace estimator should be judged by its probe-bootstrap interval and cost tables above; it estimates source-average return directly and does not replace source-uniform MSD or ball-volume measurements.

The estimator is exact in expectation; precision depends on probe count and graph structure. This synthetic result can support a separate calibration method proposal only. The runtime estimator and all thresholds remain unchanged.
