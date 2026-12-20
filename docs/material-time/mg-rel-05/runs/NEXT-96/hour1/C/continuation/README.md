# ARC-C2 · Conditional g6 returns

Short returns stayed close without time rescaling even though the far
arm's slow heat rate was 2.80 times the local rate.

[Protocol](PROTOCOL.md) frozen at `b62f119d`. Each of 32 archived
REC05 starts received one new random continuation from g3 to g6, with
two coupled roots and replay of control births on passive arms. We
fixed the [ARC-C1](../archived/README.md) g5 time factor of one and
its eight original sources per history. This does not add independent
g3 starts. The broader Q1 geometry release and C5 clock fit remain
separate. No inference about improvement over unity is possible here.

## Forecast check

[Scores](summary.json) use 20,000 shared paired bootstrap draws over
32 histories. Brackets give central Bonferroni percentile intervals for
seven quantities at nominal 95% family coverage. They describe combined
variation across archived starts and realized paths. One continuation
per start cannot estimate the conditional variance within that start.

| Process | Short return NRMSE | Far/local slow rate or frequency |
|---|---:|---:|
| Heat | .01235 [.00840, .01656] | 2.80090 [2.38228, 3.25595] |
| Lazy walk | .00915 [.00599, .01244] | 2.80091 [2.38228, 3.25595] |
| Signed wave | .04034 [.02851, .05158] | 1.67359 [1.54346, 1.80442] |

All three losses met the predicted 0.10 bound. Heat's slow rate ratio
exceeded one and the heat minus wave factor was 1.12731 [.83881, 1.45152].
The latter follows directly from comparing lambda with sqrt(lambda)
for the same slow mode. It is not independent evidence about long-time
wave propagation. Source-averaged returns were measured at ticks 2, 4,
6 and 8. This does not test all sources, front shapes or other times.

## Additional locality diagnostic

After scoring, [the support check](locality.py) used the coordinator's
[closed-walk bound](../../Q/return-locality/PROTOCOL.md) on the same
verified paths. At common-edge distance r from the edited endpoints,
lazy returns agree through 2r ticks. [Coverage](locality.json) gives
sufficient guarantees. It is possible for additional vertices to agree.

| Index set at g6 | Through 8 ticks | Through 16 ticks |
|---|---:|---:|
| All 37,326 vertices | 99.03% | 95.74% |
| Original 174 vertices | 67.40% | 51.75% |
| Actual eight probes per history | 66.99% | 53.91% |

The rates are averages over root-history pairs. The exact guarantee
covers finite-step lazy motion only. Source selection changes how much
of the graph can register a local edit within the probe window.

## Numerical audit and reproduction

[History records](records/) retain graph and trajectory hashes, all
source-averaged returns, the two shift solutions and timings. Inputs
plus fixed seeds reconstruct the arrays. Growth, returns and eigensolves
took 24.8, 32.6 and 58.8 seconds summed across tasks. Peak VmHWM was
162,836 KiB. Worst relative shift disagreement was 2.26e−10 or less.

[Independent checks](audit.json) used B3's C++ incidence kernel and
a separate motif replay for all 192 graph hashes including controls.
Direct resampling by index confirmed all estimates and interval bounds
within 9e−16. For history 1, both roots and arms, direct random-walk
matrix iteration, heat exponential action and the first-order wave
block exponential gave g6 return differences below 1.64e−15. The
deflated block iteration agreed on gaps within 9.52e−11 relative.
The g3 prefixes in the audit label the inputs. All probes are at g6.

Run here with the C1 Python environment and g++ supporting C++17.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c INPUTS.sha256
python -m pytest -q test_continuation.py
python execute.py
python verify.py | cmp - audit.json
python locality.py | cmp - locality.json
sha256sum -c EVIDENCE.sha256
```

The execution command validates and reuses completed checkpoints.
The two independent checks regenerate graphs without rewriting evidence.
To measure costs again in a separate disposable copy, omit records and
summary.json from that copy and run execute.py. Timings vary. FP64 last
digits can vary across numeric libraries. A failed checkpoint holds the
aggregate for review. The one-thread C2 scratch benchmark is separate.
