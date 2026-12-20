# E5 stochastic estimator resolution (synthetic only)

This benchmark calls the frozen `scaling._walk` with 32 sources × 32 walks and the exact fixed `RADII`/`TIMES` windows. It uses eight scratch RNG replicates per synthetic fixture and never reads campaign outputs, pilot state, or holdout data.

The report compares empirical source-uniform ball-volume, return, and geodesic MSD curves to exact finite-graph references. The branching tree is a negative control; an unresolved fit is retained as a failure rather than repaired by widening a window.

## cycle_N4096

`N=4,096`, `M=4,096`, exact source-uniform q90 distance `1843.000`.

| Observable | Exact finite-window points | Fit status counts | Mean estimate / relative RMSE | 2.5–97.5% replicate range (estimate units) | Within 5% of continuum target |
| --- | ---: | --- | ---: | ---: | ---: |
| dH | 5 | `{'NOT_IDENTIFIABLE': 8}` | 0.9803156551951878 | [0.9803156551951878, 0.9803156551951878] | 8/8 (target 1.0) |
| ds | 13 | `{'NOT_IDENTIFIABLE': 8}` | 1.012796441809568 | [0.9674410618700263, 1.0957358297301252] | 7/8 (target 1.0) |
| dw | 13 | `{'NOT_IDENTIFIABLE': 8}` | 1.9769614690748871 | [1.9357596241098627, 1.995812625879239] | 8/8 (target 2.0) |
| Volume relative RMSE | — | — | 0.0 | [0.0, 0.0] | n/a |
| Return relative RMSE | — | — | 0.10777779600178732 | [0.09175283862455062, 0.13392392194306613] | n/a |
| MSD relative RMSE | — | — | 0.04180948724302728 | [0.03031702471703214, 0.06266091844957104] | n/a |

Exact finite-reference windows:
- dH: [8.0, 16.0, 32.0, 64.0, 128.0] (5 points), fit status `NOT_IDENTIFIABLE`, estimate `0.9803156551951878`.
- ds: [8.0, 12.0, 16.0, 24.0, 32.0, 48.0, 64.0, 96.0, 128.0, 192.0, 256.0, 384.0, 512.0] (13 points), fit status `NOT_IDENTIFIABLE`, estimate `0.9877609116747752`.
- dw: [8.0, 12.0, 16.0, 24.0, 32.0, 48.0, 64.0, 96.0, 128.0, 192.0, 256.0, 384.0, 512.0] (13 points), fit status `NOT_IDENTIFIABLE`, estimate `1.9999999999999996`.

## torus_512x512

`N=262,144`, `M=524,288`, exact source-uniform q90 distance `398.000`.

| Observable | Exact finite-window points | Fit status counts | Mean estimate / relative RMSE | 2.5–97.5% replicate range (estimate units) | Within 5% of continuum target |
| --- | ---: | --- | ---: | ---: | ---: |
| dH | 4 | `{'NOT_IDENTIFIABLE': 8}` | 1.9482860972590326 | [1.9482860972590326, 1.9482860972590326] | 8/8 (target 2.0) |
| ds | 13 | `{'NOT_IDENTIFIABLE': 8}` | 1.98526330426404 | [1.7920733598965566, 2.19359284329172] | 5/8 (target 2.0) |
| dw | 13 | `{'NOT_IDENTIFIABLE': 8}` | 1.9956028705586246 | [1.9630686774458526, 2.043694928214903] | 8/8 (target 2.0) |
| Volume relative RMSE | — | — | 0.0 | [0.0, 0.0] | n/a |
| Return relative RMSE | — | — | 0.3466266054405932 | [0.2581189094692182, 0.46198451899363263] | n/a |
| MSD relative RMSE | — | — | 0.028936687120002403 | [0.021099646827710393, 0.04157158541840038] | n/a |

Exact finite-reference windows:
- dH: [8.0, 16.0, 32.0, 64.0] (4 points), fit status `NOT_IDENTIFIABLE`, estimate `1.9482860972590326`.
- ds: [8.0, 12.0, 16.0, 24.0, 32.0, 48.0, 64.0, 96.0, 128.0, 192.0, 256.0, 384.0, 512.0] (13 points), fit status `NOT_IDENTIFIABLE`, estimate `1.9755218233495504`.
- dw: [8.0, 12.0, 16.0, 24.0, 32.0, 48.0, 64.0, 96.0, 128.0, 192.0, 256.0, 384.0, 512.0] (13 points), fit status `NOT_IDENTIFIABLE`, estimate `1.9906641892841423`.

## binary_tree_depth6

`N=127`, `M=126`, exact source-uniform q90 distance `12.000`.

| Observable | Exact finite-window points | Fit status counts | Mean estimate / relative RMSE | 2.5–97.5% replicate range (estimate units) | Within 5% of continuum target |
| --- | ---: | --- | ---: | ---: | ---: |
| dH | 0 | `{'UNRESOLVED': 8}` | None | [None, None] | 0/8 (target None) |
| ds | 5 | `{'NOT_IDENTIFIABLE': 8}` | 1.2735646454805978 | [1.087461743263054, 1.5269018840805837] | 0/8 (target None) |
| dw | 3 | `{'UNRESOLVED': 8}` | None | [None, None] | 0/8 (target None) |
| Volume relative RMSE | — | — | None | [None, None] | n/a |
| Return relative RMSE | — | — | 0.14844692514944957 | [0.075584781260941, 0.2934667138658681] | n/a |
| MSD relative RMSE | — | — | 0.05421462965749904 | [0.021967999766415794, 0.13559145200266487] | n/a |

Exact finite-reference windows:
- dH: [] (0 points), fit status `UNRESOLVED`, estimate `None`.
- ds: [8.0, 12.0, 16.0, 24.0, 32.0] (5 points), fit status `NOT_IDENTIFIABLE`, estimate `1.257533475802006`.
- dw: [8.0, 12.0, 16.0] (3 points), fit status `UNRESOLVED`, estimate `None`.

## Interpretation

For the two transitive controls, ball-volume estimates are deterministic under uniform source sampling and are within 5% of continuum dimensions in all eight replicates. The independent random-walk `d_w` estimate is within 5% in all eight replicates for both controls. `d_s` is less reliable: 7/8 cycle replicates and 5/8 torus replicates are within 5%, while the replicate ranges extend beyond that margin (cycle 0.967–1.096; torus 1.792–2.194). Thus the prescribed 32×32 estimator does not robustly resolve a 5% `d_s` margin here.

The 10% relative-RMSE check passes for ball volume in 8/8 and MSD in 8/8 replicates on both transitive graphs, but return curves pass in only 4/8 cycle and 0/8 torus replicates. This limits full-curve calibration at the fixed 32×32 budget. The tree control has no valid dH window and only three dw points, both retained as unresolved; its five-point finite-window return slope is not a power-law dimension claim.

The frozen `_slope` helper labels fits made without a designated expected exponent `NOT_IDENTIFIABLE`; the numeric finite-window slopes remain available, and this label is not a Monte Carlo failure. The 10% same-graph relative curve RMSE is an estimator-calibration check, not the E5 cross-rule normalized curve-transfer test. The complete raw finite curves, MC standard errors, fit status, and source counts are retained in the JSON; compact estimates and RMSEs are in the CSV.

Single-process elapsed seconds: `22.246`; peak RSS: `205392 KiB`.
