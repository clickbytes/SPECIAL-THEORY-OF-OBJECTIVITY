# A prospective topology-targeted class exceeds the ordinary B/M source tolerance

**Evidence status: registered boundary challenge supported at g5.** The 190 complete independent root-paired histories confirm that intentionally increasing initial neighbor-weighted T probability can take the candidate-minus-balanced integrated B/M source contrast beyond the fixed absolute tolerance satisfied by ordinary REC05 matched edits. The separate U source interval remains wholly inside its own absolute tolerance. The conclusion concerns conditional source contributions, not full active geometry or physical universality.

The [prospective protocol](PROTOCOL.md) was frozen at `1bb6945e110e75498f39f017bd86c50e77e7ff18` before generating any of the 192 attempted histories. This is independent of the ordinary [96-history source transfer](../next-decision-M-active-transfer/README.md), the [64-history targeted pilot](../next-decision-M-active-intervention/README.md), and families 51/52. The targeted matched class preserves identical twenty deleted oriented slots, every vertex degree, initial slot tags and active composition, exact per-block multiset of (slot tag, insertion length on untreated graph, inserted edge line degree), and connectivity/simplicity of every switch prefix. The selection maximizes positive increments of the high-minus-low conditional neighbor score before any continuation.

## Coverage, power and primary decision

190/192 pairs completed (exact pointwise 95% feasibility [0.96288,0.998736]). History 31 root D had no positive fifth block. Both roots of history 66 had no positive first block despite 440 and 167 matched candidate comparisons respectively. Those attempts and the complete root of history 31 remain retained. No replacement or continuation failure occurred. The complete sample exceeds the predeclared 144 minimum.

The [sizing](sizing.json) centered the previous controlled pilot and inflated its paired SD by 25%, used the exact lower feasibility estimate 0.91599, and simulated a fixed target mean of 3× the original tolerance. Estimated power for 192 attempts was 95.395%; the observed SD 0.00072016 is smaller than the inflated planning SD 0.00101275. The target and tolerance were fixed before this run. No interim scoring or optional stopping.

| Primary quantity | Value |
|---|---:|
| Candidate minus balanced integrated B/M source | +0.000366462 |
| History SD | 0.000720157 |
| One-sided 95% lower Student bound | +0.000280103 |
| Prior fixed absolute reference tolerance | +0.000115828 |
| Root T and root D mean differences | +0.000300678, +0.000432246 |
| Decision | **Boundary exceeded** |

The lower bound exceeds the reference tolerance by a factor of about 2.42. In the ordinary matched REC05 transfer the corresponding simultaneous 95% interval [-0.0000930413,0.0000687985] was inside that tolerance. The targeted intervention therefore identifies a tested boundary of the ordinary paired-source equivalence. The tolerance is 5% of the earlier passive B/M mean magnitude, not a relative percent of the small source itself.

The secondary U source comparison is a separate family of one. Mean candidate minus balanced +0.0160916, two-sided 95% Student interval [0.0125621,0.0196210], wholly inside ±0.22256985 (5% of the earlier passive U mean magnitude). A nonzero mean difference can still be within this predefined equivalence tolerance. Neither decision is a simultaneous inference about the other family.

## Direct topology, composition and observed bridge geometry

All numbers below are signed high minus low. The direct topology and composition contributions add exactly to each kernel's integrated conditional source. They are algebraic terms evaluated on the evolving paired states, so they do not prove causal mediation. The secondary descriptive intervals are pointwise whole-history bootstrap intervals using 20,000 common resamples.

| Quantity | Candidate g4 | Candidate g5 | Balanced g5 |
|---|---:|---:|---:|
| B/M direct topology | 0.000143985 | 0.0000484513 | 0 |
| B/M composition | 0.0000150837 | 0.0000743130 | −0.000243698 |
| B/M total source | 0.000159068 | 0.000122764 | −0.000243698 |
| U direct topology | 0.00337870 | 0.00532214 | 0 |
| U composition | 0.000316868 | 0.00163833 | −0.00913108 |
| U total source | 0.00369556 | 0.00696047 | −0.00913108 |

The g5 candidate direct topology interval for B/M is [0.0000464151,0.0000504707], for U [0.00514605,0.00549780]. These reproduce the targeted pilot's direct contributions on new starts. The B/M difference between kernels comprises about 0.000318011 composition and 0.0000484513 direct topology (about 87% and 13% of the mean total difference). This suggests that changes in composition accompany the initially targeted neighbor effect during feedback. The balanced expected composition forcing is zero under the symmetric rule, while realized differences can fluctuate over histories.

The measured bridge geometry is a separate result. The targeted g5 initial-passive baseline averages B/M +0.0000735886 and U −0.0340940. The g5 observed contrasts are:

| Kernel | Quantity | Observed mean | Descriptive 95% interval |
|---|---|---:|---:|
| Candidate | B/M | +0.000156352 | [−0.000155336,0.000473454] |
| Candidate | U | −0.0525314 | [−0.125022,0.0185499] |
| Balanced | B/M | −0.000248741 | [−0.000569566,0.0000781842] |
| Balanced | U | −0.0679687 | [−0.140137,0.00217919] |

All four intervals include zero. Source precision does not establish a geometric improvement. The different arm pairings can alter baseline bridges and cuts even though the registered matching constraints hold exactly. The martingale residual intervals also include zero and were not equivalent by a frozen precision margin.

## Audit, resources and reproduction

[Full readout](summary.json), [per-history receipts and raw telemetry](history). Each history binds the frozen protocol hash and raw data checksum. Independent replay of edit invariants verified all 381 feasible root selections, including a partial pair. The long-double independent source audit covered 1,524 endpoint rows and 1,152,144 paired kernel events, and recomputed the primary lower bound and secondary interval. The native candidate and direct bridge martingale checks also ran through g4 on history 1. [Audit receipt](audit.log).

Actual original run lasted approximately 348 seconds with one BLAS thread, 3 GiB VM cap and nice 10. Near completion the Linux process reported VmPeak 186,676 KiB, VmHWM 135,756 KiB and one thread (sampled prior to exit, not a final peak guarantee). No production queue was edited.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c FREEZE.sha256
python size.py | cmp - sizing.json
nice -n 10 python audit.py
sha256sum -c EVIDENCE.sha256
```

Off-ledger replay is available through `nice -n 10 python audit.py --replay`. The current result calls for a geometry-aware test of the source contribution under other grammar, feedback and larger sizes, retaining the separately measured bridge observables. The [coupling-disagreement bounds](../next-decision-M-active-bound/README.md) identify how unequal motif growth can weaken the passive upper law. No active asymptotic or physical inference is claimed.
