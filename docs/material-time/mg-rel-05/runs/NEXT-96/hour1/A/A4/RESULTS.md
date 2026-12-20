# NEXT-96 · Exploratory three-band pilot

Longer insertions increased the average normalized gap in this selected design, with individual reversals and no Holm-adjusted result below 5%.

The [protocol](PROTOCOL.md) and [input hashes](FREEZE.sha256) were frozen at 3b0e46d4. The [eligibility file](eligibility.json) covers all 16 cases. All passed the geometry check before any gap calculation. The largest g3 Z spread was 1.397% of the untreated value. Nine root cases had exactly equal Z across bands, including both roots of history 4. All 480 graph records completed with [no failures](failures.json). Repeated g3 arms and both roots belong to one history. There are only eight independent histories.

## Prespecified g5 passive results

Ratios are geometric means. For U and Z the first arm minus the second is shown. Brackets give simultaneous approximate 95% intervals over the nine contrasts. The [full table](contrasts.json) includes marginal intervals, root means, directions, earlier sizes, active growth and quantile controls.

| Contrast | Estimate [joint interval] | Two-sided raw / Holm p |
|---|---:|---:|
| Far / short gap | 1.629 [1.229, 2.161] | .00781 / .07031 |
| Middle / short gap | 1.194 [1.075, 1.327] | .01563 / .10938 |
| Far / middle gap | 1.365 [1.113, 1.674] | .00781 / .07031 |
| Far − short U | −.129 [−.466, .208] | .46875 / 1 |
| Middle − short U | −.039 [−.385, .307] | .75781 / 1 |
| Far − middle U | −.089 [−.273, .094] | .28125 / 1 |
| Far − short Z (millions) | −15.56 [−56.30, 25.19] | .46875 / 1 |
| Middle − short Z (millions) | −4.74 [−46.56, 37.09] | .75781 / 1 |
| Far − middle Z (millions) | −10.82 [−33.08, 11.44] | .28125 / 1 |

A two-sided exact sign flip with eight histories and all signs aligned has minimum p of 2/256. With nine tests the smallest possible first Holm value is .07031. The bootstrap intervals and exact sign flips answer different questions and can disagree in this small pilot. The signs assume symmetry under the null. The registered exact-Z sensitivity subset contains only h4, whose paired far/short ratio was 1.886. This one case cannot support population inference.

The g5 far/short ratio was 1.600 under active growth and 1.612 using common quantiles. The quantile coupling changed mean tag mismatch relative to shared branch ranks by −1.54, −1.71 and −1.42 percentage points for short, middle and far respectively. Couplings differ at the paired-path level. No distinct marginal transition law follows.

## Post hoc challenge to deterministic explanations

The [bridge profiles](profiles.csv) compare every passive triple with labeled vertices. For h1 T, h2 D, h3 D, h4 T, h5 D and h8 D the complete list of bridge slots, endpoints and induced vertex partitions was identical across the three bands at each size. Each partition is represented by the exact integer bit set of vertices on the side excluding vertex zero. In h2 D the g5 gaps, multiplied by one million, were 10.379, 13.370 and 47.172. Their order survives exact rational thresholds 12 and 20 in those units. Even the full bridge list and its vertex partitions cannot determine the gap. This leaves open the contribution of alternative paths, reattached endpoints and the internal organization of regions without bridges.

History 6 T gives the opposite strict order. Its g5 values were 25.298, 24.654 and 23.515. The [rational certificates](signs.json) at 25 and 24 confirm this reversal. A larger gap for the longest arm after averaging both roots in all eight histories conceals this exception. The thresholds and examples were selected retrospectively. They check inequalities only.

## Audit and reproduction

[Training rows](training.jsonl) reference the [graph and draw archive](snapshots.npz). The [receipt](receipt.json) uses the common Q0 baseline and records the frozen code hashes. Selection took 14.29 s and measurement plus analysis 29.56 s on one CPU, with 6,717,989 bytes of core evidence. Maximum normalized eigenpair residual was 5.97×10⁻¹⁴. The independent replay recovered all 480 graphs using the native REC growth implementation, exactly matched bridge volumes via fundamental-cycle boundary counters and obtained a maximum relative gap discrepancy of 2.15×10⁻¹¹ by block inverse iteration.

After the [protocol replay](PROTOCOL.md), from MG5 under the same environment run the following.

~~~bash
dir=runs/NEXT-96/hour1/A/A4
python "$dir/validate4.py"
python "$dir/bridge_profiles.py"
python "$dir/sign_audit.py"
~~~

The pilot excludes g6 and does not establish a general dependence on length at fixed geometry. A fresh test requires an independently frozen prediction and histories.
