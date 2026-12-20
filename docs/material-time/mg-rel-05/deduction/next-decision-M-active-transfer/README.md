# The paired integrated source agrees between candidate and balanced at g5

**Evidence status: supported in the registered tested range for the two aggregate source contrasts.** All 96 attempted new paired histories completed with both roots and both kernels. Exact pointwise 95% feasibility interval [0.96230,1]. This is an independent prospective transfer of the earlier exploratory pilot's paired comparison. It has no standing as the main campaign family 51/52. The [frozen protocol](PROTOCOL.md) was committed at `c14a4b04df` before collecting new data.

Primary comparison is candidate minus balanced integrated *conditional T-birth source* for the signed far-minus-local memory contrast. Both kernels share physical slot draws and uniforms. The two margins are absolute and fixed using **5% of the magnitude of the original pilot passive mean**, including U's margin 0.22256985. They do not measure 5% equivalence relative to the small source itself. The test does not declare equality of active geometry, realized trajectories, absolute bridge statistics or spectral gaps.

| Quantity | Mean source difference | Simultaneous 95% interval | Absolute tolerance | Decision |
|---|---:|---:|---:|---|
| B/M | −0.0000121214 | [−0.0000930413,0.0000687985] | ±0.0001158282 | Inside |
| U | −0.0000685750 | [−0.00278766,0.00265051] | ±0.22256985 | Inside |

Two-cell Bonferroni Student intervals span a family error of 5%. The complete [readout](summary.json) retains pointwise bootstrap intervals from 20,000 common whole-history resamples, all root-paired means and secondary strata. [Sizing](sizing.json) simulated resolution of 92.76% at 80 histories and 96.585% at 96 with 25%-inflated centered pilot paired differences. Actual history SD for B/M was 0.00034813, larger than planning SD 0.00024787, and U 0.0116978 versus 0.00784308. Thus the original assumed power was optimistic, but both observed simultaneous intervals satisfy the fixed tolerance without adjusting the margin or sample.

## New structure-specific information

The signed candidate-source decomposition was registered before new continuations. Initial aligned composition makes its topology term directly identifiable as δ variance across matched starts.

| Level | Component | B/M mean (history SD) | U mean (history SD) |
|---|---|---:|---:|
| g4 | Candidate composition | −0.000084561 (0.0012064) | −0.0017043 (0.0173278) |
| g4 | Candidate direct topology | −0.0000001535 (0.00003098) | −0.000001367 (0.00066549) |
| g5 | Candidate composition | −0.000065439 (0.0014508) | −0.0030452 (0.0450185) |
| g5 | Candidate direct topology | 0.0000005538 (0.00001183) | 0.000011283 (0.00106870) |

Averaging both signs of initial topology edits obscures their conditional effects. The predeclared high-amplitude stratum has |ΔN12 at g3|≥4 (pilot upper quartile). It contains 79 of 192 roots, across 64 histories. Low stratum contains 113 roots across 81 histories, including 19 zeros. Both roots may contribute to different strata within one history. The signed orientation estimate multiplies each root's weighted direct topology source by sign(ΔN12 at g3), accounting for paired history clustering via block bootstrap.

| Level | Stratum | Orientation-aligned B/M direct source (pointwise 95%) | Orientation-aligned U direct source (pointwise 95%) |
|---|---|---:|---:|
| g4 | High | 4.9482e−5 [4.3016e−5,5.6215e−5] | 0.00116791 [0.00104575,0.00129612] |
| g4 | Low | 1.2413e−5 [8.8348e−6,1.5999e−5] | 0.00029417 [0.00022724,0.00036125] |
| g5 | High | 1.6058e−5 [1.2988e−5,1.9140e−5] | 0.00182795 [0.00162196,0.00204058] |
| g5 | Low | 4.3710e−6 [2.5141e−6,6.1889e−6] | 0.00046328 [0.00034477,0.00057824] |

The high initial topology amplitude associates with a larger orientation-aligned contribution at both later sizes. This is a structure-specific persistence signal under an intervention with degree, deleted-slot and initial tag controls. REC05 deliberately separates insertion length ranges, so its result does not isolate topology from distance. A separate exact-length matched intervention is needed.

## Prespecified g6 calibration

The first 16 histories continued to g6 (46,656 edges), retaining both g5 observations and the g6 outputs. This subset has no registered g6 equivalence target. Paired source difference B/M mean −0.00008564, SD 0.00028805, pointwise bootstrap interval [−0.00024035,0.00002441]. U mean −0.003031, SD 0.013980, interval [−0.010397,0.002746]. Orientation-aligned high-stratum U contribution is +0.002862 [0.002078,0.003679] over 18 roots; low-stratum +0.000500 [−0.000185,0.001168] over 14 roots. This calibration permits prospective sizing for a larger g6 study; it does not extend the g5 tolerance finding.

## Audit and reproduction

The [history directory](history) stores 96 atomic JSON receipts and 96 compressed integer telemetry files. Each receipt carries the data hash and frozen protocol hash. 832 endpoint rows and 1,078,272 paired kernel events were independently audited for integer ranges, count transitions, all source components and endpoint normalization using long-double reverse weights. Both primary intervals were recomputed independently. [Audit receipt](audit.log). A native candidate and direct bridge martingale check was also performed at every event on the first paired history through g4; endpoint tracker totals and reverse-weight calculations passed throughout.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c FREEZE.sha256
python size.py | cmp - sizing.json
nice -n 10 python audit.py
sha256sum -c EVIDENCE.sha256
```

For full off-ledger replay use `nice -n 10 python audit.py --replay`. The online runner reuses an existing history only after verifying its frozen scope and data checksum; the manifest binds all final outputs. No main-campaign release was opened. Next decision is a controlled high-versus-low initial topology forcing contrast with identical inserted tag/length/degree multisets and new starts, followed by g6 validation only if precision is feasible.
