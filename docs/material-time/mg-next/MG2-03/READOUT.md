# MG2-03 — Growth coupled to discrete matter

G2 FAIL within the tested primary growth and robustness models. [results.json](results.json) is the authoritative current checkpoint and lists every missing growth cell. The growth executable consumes the accepted local partition functions of [MG2-02](../MG2-02/READOUT.md). Each snapshot contains edges, the complete state of both spin sectors and a cumulative event ledger with removed, added and heat-bath energy changes. Total energy is recomputed exactly at every size and asserted equal to the ledger. Connectedness and maximum degree are checked at each snapshot. C2 is coupled to C1 through an exactly shuffled gadget sequence in each size block, with equal counts verified.

The C3 variant performs four heat-bath draws restricted to the four new interior vertices. This implements the protocol condition excluding additional updates of old matter states. C4 records edge proposals until acceptance with a limit of 1000.

## Completed growth screen

All 560 scheduled growth cells are present. These include 160 primary cells and 400 sensitivity cells for the other five beta/lambda combinations. All C1/C2 composition controls passed. At beta=0, C0 and C1 had identical full event histories, graphs and spin states in all 32 paired size/parameter/history controls.

COMPUTED. The paired F64 improvement is F64(C2)-F64(C1), with positive values favorable to matter-coupled growth. Bootstrap intervals use whole independent histories.

| N | Mean paired improvement | 95% percentile interval |
|---:|---:|---:|
| 174 | 0.010057 | [-0.025862, 0.045977] |
| 1038 | -0.025771 | [-0.050337, -0.001204] |
| 6222 | 0.001808 | [-0.003978, 0.008679] |
| 37326 | -0.003402 | [-0.006956, 0.000157] |

REFUTED. The preregistered F64 improvement threshold of +0.10 is not reached for this growth mechanism in the tested size/history grid. No individual primary C1/C2 pair achieves +0.10. At the largest size the strongest favorable pair is +0.004635. The observed preference for D and T varies with matter (a local result already independently verified in MG2-02), and the main C1 largest-size event counts over eight histories are:

| Terminal disagreement | D count | T count | D fraction |
|---|---:|---:|---:|
| Neither | 26786 | 31083 | 0.462873 |
| t only | 73 | 67 | 0.521429 |
| s only | 8592 | 8016 | 0.517341 |
| Both | 17 | 14 | 0.548387 |

t-disagreeing configurations are rare at the chosen microscopic coupling and temperature. These event totals are descriptive, since events within one history are correlated. ## Matched perturbation screen and G2 decision

All 40 largest primary graphs (eight independent histories for each of five variants) have complete basic measurements at 0%, 2%, 10% and 25% actual net changed relations, in both uniform and energy-accepted branches. All 320 branch/threshold rows reached their declared fractions. Each row preserves attempts, accepted operations, invalid proposals, energy-rejected proposals, bridge diagnostics, 32-source volume/distance data and resulting graph snapshot hashes. The 0% baseline references the corresponding original graph.

The energy-accepted branch uses the same symmetric degree-preserving local proposals as the uniform branch, with fixed vertex matter states and acceptance exp(-beta max(0, Delta U)). This is a fixed-state Metropolis rule. The achieved net fraction, rather than acceptance rate or proposal count, is matched across model branches.

At N=37,326, the mean paired F64 improvements and 95% whole-history percentile intervals (10,000 resamples) are:

| Changed relations | Uniform switches | Energy-accepted switches |
| --- | ---: | ---: |
| 0% | -0.003402 | -0.003402 |
| 2% | -0.003972 | -0.003828 |
| 10% | -0.004374 [-0.007743, -0.001366] | -0.004692 [-0.008098, -0.002143] |
| 25% | -0.002100 | -0.004022 |

The 10% actual net fractions for C1 range from 0.100009 to 0.100030. In the energy-accepted C1 branch, 1,907 energetically costly proposals were rejected across eight histories during the 2%-to-10% segment. The achieved fraction still matches the uniform branch. Per-history and per-threshold observations are in [robustness-results.json](robustness-results.json). The paired mean distance at 10% for C1 minus C2 was -3.86 (interval [-8.47, 0.63]) with uniform switches and -4.08 ([-8.88, 0.63]) with energy acceptance.

**G2 decision**

1. COMPUTED. Matter changes local topology probabilities in the finite Gibbs model (MG2-02).
2. COMPUTED. C1 and C2 differ in F64 despite exactly matched blockwise composition. The unperturbed n=1038 interval and both n=37,326 10% perturbation intervals exclude zero in the unfavorable direction. This is a finite-history distinction beyond the composition control and does not establish a general large-scale geometry mechanism.
3. REFUTED in the tested range. The preregistered F64 improvement of at least +0.10 is absent in unperturbed growth and in both 10% robustness branches. G1 has not passed. G2 consequently fails the required geometry-improvement screen.

## Unperturbed geometric comparison

All 160 main unperturbed geometry cells were completed, including exact smaller spectra and the preregistered costly spectral histories 51–54. The full paired measurements, uncertainty summaries and held-out size predictions are in [geometry-results.json](geometry-results.json), computed by [analyze_geometry.py](analyze_geometry.py).

Across the eight histories, the mean distance exponent alpha for C1 is 0.39745 and for matched C2 is 0.39928. The power-law predictions fit the three smaller sizes and outperform the logarithmic predictions at the held-out largest size in six of eight C1 and eight of eight C2 histories. Mean held-out relative error is 0.128 (power) and 0.267 (log) for C1, compared with 0.093 and 0.291 for C2.

The volume and exit-time four-radius fit exists for all eight histories of each variant at N=37,326. It is unavailable at the three smaller sizes because the frozen volume window contains too few consecutive radii. C1 has mean dH=2.029 and dw=2.433, C2 has mean dH=1.963 and dw=2.441. The paired dH difference C1-C2 is 0.0662, with a whole-history percentile interval [0.0248, 0.1075]. This is another measured finite-model distinction beyond composition.

For the four largest spectral histories, C1 and C2 mean plateau lengths are 10.19 and 9.06 octaves, and mean spectral dimension on the plateau is 1.477 and 1.496. The mean d_s−2dH/dw difference is -0.222 and -0.079, respectively. Mean C1/C2 rank-eight participation ratios are 0.569/0.577 and rank-sixteen ratios 0.653/0.631. These diagnostics retain the finite-volume and trap/localization controls.

At the session checkpoint 10/240 nonzero full perturbation diagnostic rows are complete; 230 remain pending. The 80 zero-threshold branch references reuse the unperturbed geometry. The complete pending cell list is in [results.json](results.json). Resume the expensive stage with the unchanged protocol. The basic robustness results do not replace the expensive observations. Their completion status is explicitly tracked by [results.json](results.json).

## Checkpoint and reproduction

The run is staged. First execute the growth sweep, then the geometry and robustness diagnostics, which are more costly. An unfinished diagnostic stage stays explicitly pending.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py --robustness-basic --budget 300
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python analyze_robustness.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python analyze_geometry.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py --diagnostics --budget 1200
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py --summarize
```

All commands run from this directory. The [execution source history](execution-sources.json) pins the shared geometry helpers to archived versions and records the orchestration changes. The last command consolidates existing checkpoints without recomputing. No gate is promoted based on the intermediate rows.
