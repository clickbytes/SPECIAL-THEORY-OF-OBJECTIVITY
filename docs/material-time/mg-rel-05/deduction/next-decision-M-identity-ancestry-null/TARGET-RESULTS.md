# The identity flip rate reverses the ordinary F64 ordering effect

**Evidence status: fresh exploratory direction and analytic-null calibration in the tested g6 range.** All 32 independent histories completed both roots, all three conditions and all three source/own-shuffle arms (576 total records; exact pointwise 95% feasibility [0.89112,1]). The [target protocol](TARGET-PROTOCOL.md) was frozen at 7c41b70fad6c8c49a0230dbf0ffa3f59e2c056d9, before any new sampling. Independent seed family 0x4d3341b1. The geometry agent's candidate target uses a different family and remains an independent comparison. No main 51/52 opened.

Three identity conditions vary the effective symmetric flip rate f=(1−q)ε. All controls preserve each source's exact block birth D counts, and age controls preserve counts within logarithmic parent age strata. Native 10% disturbance and F64 metric unchanged. The primary 12-cell family uses whole-history root-specific contrasts and two-sided Bonferroni Student intervals (5% joint family error).

| Condition/control | T benefit [simultaneous 95%] | D benefit [simultaneous 95%] |
|---|---|---|
| f=.5 exact | −.000873 [−.004647,.002901] | +.001584 [−.002340,.005508] |
| f=.5 age | −.000808 [−.005680,.004064] | +.000409 [−.003764,.004583] |
| f=1 exact | −.065973 [−.070617,−.061329] | −.066553 [−.071037,−.062069] |
| f=1 age | −.065818 [−.070396,−.061240] | −.065323 [−.069838,−.060808] |
| f=.07 exact | +.129337 [.114224,.144449] | +.157267 [.145147,.169387] |
| f=.07 age | +.128503 [.113355,.143651] | +.157332 [.145595,.169069] |

Benefit = F64(shuffle)−F64(source), in absolute vertex fractions. The exchangeable f=.5 identity null has all four intervals inside the fixed ±.02 calibration margin (in fact within ±.006). Deterministic anti-persistence f=1 yields a negative benefit in all four cells, approximately −6.6 percentage points. Persistent f=.07 yields positive benefits of roughly 12.9–15.7 points. The signs survive age control. This is a finite independent replication of the ordinary sign reversal under identity. There was no 90% power assertion or separate confirmatory status for this distinct calibration.

## Mechanism

Mean parent→birth agreement, averaging roots and histories at g6:

| Condition | Identity source | Own exact shuffle | Own age shuffle |
|---|---:|---:|---:|
| f=.5 null | .50045 | .49976 | .49991 |
| f=1 parity | 0 exactly | .49893 | .49768 |
| f=.07 persistence | .93039 | .54625 | .54798 |

The measurements agree with the exact identity expectation 1−f. At f=.5 the analytic exchangeability result guarantees zero expected benefit for either matched permutation, because conditional on physical slot ancestry the iid fair birth sequence is uniform within every fixed birth-count stratum. At f=1 the actual source is deterministic root-depth parity, and candidate's event rule is identical at q=0, ε=1. The large-graph sign reversal supports the relevance of parent persistence/anti-persistence, with the [tiny exact counterexample](README.md) demonstrating that correlation alone does not logically force a F64 sign for every graph/root. At f=.07 composition remains affected by inheritance, and exact/age shuffles preserve cumulative rather than necessarily active counts. [Descriptive active/count readout](target-secondary.json) retains both quantities.

## Scope and audit

[Full g5/g6 base/disturbed readout](target/summary.json), [all atomic histories and raw arrays](target). The prospective direction check concerns F64 at g6 and no rank16 was registered for this parameter calibration. The [independent audit](target-audit.json) regenerated all 576 source/control sequences from physical slots and branch uniforms, verified 8,106 exact/age-stratum records, ordered graph/tag/count fields, root complements and 2,304 exact active/birth endpoint identities, independently recomputed all 12 primary intervals, and checked native F64 by replaying the first and last histories. No full duplicate all-history metric batch was required after these independent checks. All outcomes and failures stay recorded. The [equal-f identity law](EQUAL-F.md) supplies a future parameter-control null.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c TARGET.sha256
nice -n 10 python target.py --output /tmp/mgrel-m-identity-target-replay
cmp target/summary.json /tmp/mgrel-m-identity-target-replay/summary.json
nice -n 10 python audit.py --folder target
python target_secondary.py | cmp - target-secondary.json
sha256sum -c TARGET-EVIDENCE.sha256
```

The next discriminating experiment can compare equal f at different copy probability r, and a first-order transition-preserving surrogate in noisy regimes after constrained mixing development. No further experiment is admitted by this result.
