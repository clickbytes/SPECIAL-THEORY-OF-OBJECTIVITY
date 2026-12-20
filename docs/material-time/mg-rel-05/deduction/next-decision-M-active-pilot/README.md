# The active source correction is measurable but noisy across histories

**Evidence status: exploratory, 32 complete independent g3 histories.** All attempted matched starts passed in both roots (exact pointwise 95% feasibility interval [0.8911,1]). The three kernels completed g4/g5 with no missing root or arm. Exact identity source is zero event by event. Candidate and balanced sources have similar finite-sample behavior under common draws. All 12 simultaneous forced-residual intervals contain zero; none achieves the frozen ±5% precision criterion. No active-mean equivalence claim follows.

[Prospective freeze](PROTOCOL.md) at commit `b5f3939b04`. Inputs follow [original REC05 matched edits](../../recovery05/PROTOCOL.md), [active-source proof](../next-decision-M-active/README.md) and the [bridge laws](../transport/PROOFS.md). Neither family 51 nor 52 was opened. Data and inference [per-history records](histories.json), [integer telemetry](telemetry.npz), [primary readout](summary.json).

## Mean contrasts and uncertainty

All quantities here are far minus local, first pooled over paired roots then averaged across histories. B/M units are ×1000 in the tables. U measures unavoidable bridges between independently degree-weighted vertices. The conditional source predictor integrates both arms' exact conditional probability of a T birth *before each event*. The source is not an observed birth count. The forced predictor adds this path-specific integrated conditional source to the passive prediction. The difference between the observed terminal quantity and the forced predictor is a weighted martingale residual, with zero expectation in the analytic model and nonzero realized values.

| Kernel | Level | Quantity | Passive | Integrated source | Forced | Observed |
|---|---:|---|---:|---:|---:|---:|
| Candidate | 4 | B/M ×1000 | -9.7108 | 0.3690 | -9.3418 | -8.5962 |
| Candidate | 4 | U | -3.1159 | 0.00460 | -3.1113 | -3.0577 |
| Candidate | 5 | B/M ×1000 | -2.3166 | 0.4641 | -1.8525 | -1.6819 |
| Candidate | 5 | U | -4.4514 | 0.01438 | -4.4370 | -4.4996 |
| Balanced | 4 | B/M ×1000 | -9.7108 | 0.3677 | -9.3431 | -8.5841 |
| Balanced | 4 | U | -3.1159 | 0.00441 | -3.1115 | -3.0572 |
| Balanced | 5 | B/M ×1000 | -2.3166 | 0.4840 | -1.8326 | -1.6477 |
| Balanced | 5 | U | -4.4514 | 0.01434 | -4.4371 | -4.4983 |
| Identity | 4 | B/M ×1000 | -9.7108 | 0 | -9.7108 | -9.5124 |
| Identity | 4 | U | -3.1159 | 0 | -3.1159 | -3.0705 |
| Identity | 5 | B/M ×1000 | -2.3166 | 0 | -2.3166 | -2.2505 |
| Identity | 5 | U | -4.4514 | 0 | -4.4514 | -4.4903 |

| Kernel | Level | Quantity | Simultaneous source interval | Simultaneous forced residual interval |
|---|---:|---|---:|---:|
| Candidate | 4 | B/M ×1000 | [-0.2700,1.0079] | [-0.5231,2.0144] |
| Candidate | 4 | U | [-0.00433,0.01353] | [-0.3943,0.5015] |
| Candidate | 5 | B/M ×1000 | [-0.2934,1.2216] | [-0.3184,0.6597] |
| Candidate | 5 | U | [-0.00951,0.03827] | [-0.8800,0.7549] |
| Balanced | 4 | B/M ×1000 | [-0.2620,0.9974] | [-0.5007,2.0186] |
| Balanced | 4 | U | [-0.00436,0.01319] | [-0.3936,0.5021] |
| Balanced | 5 | B/M ×1000 | [-0.2637,1.2317] | [-0.3018,0.6715] |
| Balanced | 5 | U | [-0.00941,0.03809] | [-0.8793,0.7569] |
| Identity | 4 | B/M ×1000 | [0,0] | [-0.8532,1.2499] |
| Identity | 4 | U | [0,0] | [-0.4008,0.4915] |
| Identity | 5 | B/M ×1000 | [0,0] | [-0.2550,0.3871] |
| Identity | 5 | U | [0,0] | [-0.8696,0.7918] |

Bonferroni Student intervals span 36 tests with family error 5%; [summary](summary.json) retains whole-history bootstrap pointwise intervals and passive residuals. Eight of twelve source intervals fit the 5% margin (four exact identity cells, four U cells). Four B/M candidate or balanced source cells remain unresolved. All 12 passive and 12 forced residuals are unresolved. All candidate and balanced per-history squared-error differences between forced and passive predictions are descriptively negative. This is compatible with improved conditional prediction but has no separately registered inference.

## Retrospective decomposition

A secondary, post-readout [source split](decomposition.py) evaluates exact linear components of the candidate conditional probability difference, Δp=0.75Δx+0.375Δδ. Their weighted integrals add to the frozen predictor, independently checked on every history.

| Level | Measure | Composition contribution mean (history SD) | Direct topology contribution mean (history SD) |
|---|---|---:|---:|
| 4 | B/M | 0.00036074 (0.00102706) | 0.000008225 (0.00003024) |
| 4 | U | 0.0044188 (0.0143261) | 0.0001834 (0.0006622) |
| 5 | B/M | 0.00046304 (0.00122079) | 0.000001038 (0.00001236) |
| 5 | U | 0.0141089 (0.0384337) | 0.0002721 (0.0010795) |

At g5 the paired candidate-minus-balanced integrated source difference is -1.9933e-5 for B/M (pointwise 95% [-9.1426e-5,5.1561e-5]) and +4.0469e-5 for U ([-0.002222,0.002303]). This smaller paired variance offers a more efficient test than individually estimating two noisy source means. Equal expected composition in balanced gives an analytic zero-mean control, yet realized paired composition differences may be large. The pilot cannot estimate the population contribution of an individual topology intervention with 5% precision. [All retrospective point estimates and intervals](decomposition.json).

## Verification

The telemetry contains 192 paired kernel trajectories, 1,512 events each, 290,304 paired events (580,608 arm updates). The six audit trajectories (two roots by three kernels in history 1) test the full candidate neighbor sum and balanced-copy symmetry before each event through g4, and match the native candidate graph state after every event. For these trajectories independent actual B,Z sequence residuals telescope to the terminal forced residual. All endpoint source integrals agree with a backward weighting calculation. Identity retains identical active tag trajectories and actual motifs across the two edited arms. The independently implemented [audit](audit.py) validates integer ranges, count transitions, every g4/g5 endpoint source and all 36 simultaneous intervals, and supports off-ledger replay. Frozen data include the exact g3 slot edges and tags, switch selections and all integer source arrays.

The independent long-double audit verified 384 endpoint rows and all 36 intervals. It counted 1,578 candidate and 1,527 balanced motif mismatches, and zero identity mismatches. Off-ledger replay reproduced all three frozen data artifacts byte-for-byte. The [run](run.log) and [audit receipt](audit.log) retain the completion counts.

The method uses explicit active graphs through g5. It does not derive active asymptotic exponents or validate the passive canonical sampler for asynchronous births. Larger g may alter both direct topology and composition contributions. The new data may inform the design of independent paired equivalence tests; they are development data for that purpose.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c FREEZE.sha256
nice -n 10 python audit.py --replay
sha256sum -c EVIDENCE.sha256
```
