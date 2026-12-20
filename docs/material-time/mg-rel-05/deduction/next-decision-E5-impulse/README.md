# E5 fresh A/B impulse probes — exploratory size transfer

21 December 2026. A/B transfer in the tested asynchronous setting remains unresolved as a complete geometric universality claim. The sparse impulse method resolves finite-window ds and dw in all 256 graph measurements, but the frozen volume window resolves no dH. Eight new paired histories per rule/kernel and both roots were used, with g3–g5 training and g6 held out. No blind grammar C or native confirmation/validation histories were constructed.

## Chronology and calibration

The [protocol](PROTOCOL.md) was frozen at `cdf326dde3`, refined before outcomes at `7469a49261`, and calibration was committed at `08cdff62f2`. All 64 training chains and their fitted transfer parameters were locked at `424e7fd0c4` before any held-out g6 measurements. The [pairing clarification](DIAGNOSTIC-PAIRING-CLARIFICATION.md) records independent root-specific diagnostic streams, while growth streams and within-root diagnostic probes are shared across compared arms. The [calibration](calibration.json) verifies the independent dense and analytic/orbit reference curves. Dense diagonal discrepancy was at most 1.62e−14, half-step quadratic discrepancy <2e−16 and mass error <2.36e−14. Large cycle, torus and branching tree finite-window ds relative errors were .03%, .743%, and .586%; the irregular tree source dw error was 5.16% and volume curve normalized RMSE .119. These calibration failures remain visible. Exact conditional impulse propagation removes sampled endpoint noise; finite source and stochastic trace sampling remain.

## Observations

The following intervals are descriptive whole-history percentile bootstrap intervals (not simultaneous equivalence tests). Relative exponents are B minus A divided by A; direct curve RMSE uses training-normalized curves on common support.

| Kernel | Observable | Relative exponent difference (95% interval) | Direct curve nRMSE (95% interval) | Shared/separate training power model g6 nRMSE |
|---|---|---:|---:|---:|
| candidate | ds | −.03011 [−.03206, −.02815] | .03748 [.03588, .03916] | .03903 / .03752 |
| candidate | dw | +.03518 [.03051, .03979] | .04902 [.04068, .05702] | .09768 / .09707 |
| identity | ds | −.03065 [−.03261, −.02867] | .03848 [.03722, .04004] | see raw report |
| identity | dw | +.03533 [.02936, .04175] | .09911 [.09152, .10750] | .11555 / .09710 |

All 32 graph chains per kernel have valid ds and dw at all four sizes. No graph satisfies the fixed minimum four radii before the N/10 volume cutoff. The relation ds−2dH/dw is therefore unassessed. The identity dw curve interval straddles the 10% margin; shared model error exceeds it. Power model fits outperform the tested log/exponential alternatives in these finite windows, without establishing an asymptotic law. The [complete held-out report](holdout-report.json) retains all comparisons, support masks and individual errors. The eight histories cannot establish equivalence and the missing dH prevents the full H4 decision. The separate [synchronous construction](../next-decision-E5-synchronous/README.md) provides an analytical counterexample to global gap/diameter universality in a different, matched class.

## Evidence and reproduction

Training required about 1m56s, held-out computation 12m18s (one BLAS thread, 3 GiB VM, nice 10). [Independent audit](audit.json) regenerated all 256 native graph hashes and checked raw curve semantics, and independently reran all 16 fixed first/last history, root T, candidate, A/B g3–g6 full probe measurements successfully (1m14s). The complete raw output and evidence manifest are retained. The full computation replay has not been run a second time; the audit is a fixed subset replay plus all-graph reconstruction and raw curve checks.

Run `bash replay.sh` to verify all manifests, recompute fits/reports from retained curves and rerun the independent subset. Run `bash replay.sh full` to additionally generate all training and held-out outputs in a fresh scratch directory, compare their hashes and repeat the audit. Full replay scratch data are preserved at the printed path.
