# Complete E1 pilot • 20 December 2026

**The pilot reproduces a large effect of ordering at fixed composition, but cannot establish universal geometry or a unique benefit from copying neighbours.**

## What changed

The [23:31 drained window](../../window-evidence/pilot-1797805628747127882.json)
verified 8,842/17,680 pilot tasks, including 80 E1 growth and 752 E1 depth tasks,
448 spectra and 608 verified ranks. The [23:33 history window](../../window-evidence/history-1797805945651931762.json)
separately records 1,921/1,984 historical tasks. Native evidence commits
3d648b4d949a8d3f16afb611f915477d7e579345 and 39262b04c85277ef39cfb6127e41123bc6846fbf
have [pilot](archive.json) and [historical](history.json) staging receipts.
This advances the [previous assessment](../next-decision-Q-hour2/READOUT.md).
E4 still lacks 454/8,000 tasks. No ranking or extension of its grid here.

The [protocol](../../PROTOCOL.md) fixes q=.50 and ε=.25 for E1.
Family 50 histories 201–208 are eight independent blocks. Both roots, controls,
sizes and disturbances stay paired. All 64 non-reference gate outcomes are
available. No history is excluded, including h208. [Native report](pilot.json)
uses 10,000 paired resamples, 95% simultaneous max-deviation intervals across
22 columns including redundant signs, and separate Holm families for p-values.
The CLI lists 20 exploratory columns plus two directed ones. At n=8 coverage
of bootstrap intervals is uncertain. This is pilot evidence only.

| Target | Observed g7 estimate [interval] or count | Interpretation |
|---|---|---|
| H1 active D share, candidate D-root minus T-root | .03244 [−.00843,.07330] | Inside ±.10 |
| H1 cumulative D fraction, same sign | .03485 [−.00909,.07879] | Inside ±.10. Minimum minority over all eight arms and histories .45386 exceeds .05 |
| H2 shuffle minus candidate F64 after 10% degree-preserving disturbance, T root | .12497 [.12105,.12890] | 8/8 positive. Mean ≥.10 and lower >0 |
| H2 same, D root | .13230 [.12462,.13998] | 8/8 positive. Both one-sided sign-flip p=.00390625, Holm=.0078125 under sign symmetry |
| G1 seven arms, including both candidate roots | each 8/8, one-sided marginal 95% lower .68766 | Above 2/3 marginally |
| G1 shuffle T root | 7/8, lower .52932 | Required lower bound misses 2/3. No all-arm pass |
| U1 | INCONCLUSIVE | Pilot continuous criteria met, gate unresolved and no independent confirmation |
| U2–U4, H3–H7 | No promotion | Prior [status and limitations](../next-decision-Q-hour2/READOUT.md) remain. U0 unchanged |

All eight arms had 6/6 in the fixed first block against the old 4/6 diagnostic.
Two remaining histories do not form another six. The failure on shuffle T h208
is real. Its unperturbed g7 distance prediction error was 20.46% for power
versus 19.35% for log. The disturbed comparison passed. The [gate](../../diagnostics.py)
returns early on the former. It does not imply a failed eigensolver.
At the planning allocation .05/12, even 8/8 gives lower .50405 and 7/8 gives
.35834. These lower bounds quantify uncertainty, not rejection of a true
rate above 2/3.

## Mechanism and limits

[Direct row cross-check](check.py) and [all 152 secondary contrasts and eight
history vectors](secondary.json) include both sizes, base/10%, seven thresholds,
rank-8/16 PR and trap shares, spectral medians and plateau lengths.
Their exploratory family has its own 10,000 whole-block simultaneous bootstrap.
All 16 matched sequences differ while retaining exact D counts in each of
five growth blocks. F64 counts vertices in the union of smaller sides of
bridges of size at most 64, divided by graph size. A change of .125 is
12.5 percentage points of vertices, not a relative speed or energy change.

* The g7 base F64 differences were .13342 and .14077. After disturbance,
  rank-16 trap-share differences are .12110 [.11092,.13128] and .12122
  [.10980,.13264]. The F16 and F256 directions agree. The half-graph interval
  spans zero for T. PR16 spans zero for T and is negative for D. Plateau
  duration spans zero for D. A uniform improvement of all metrics is unsupported.
* At g7 after disturbance, balanced minus candidate F64 is .00024
  [−.00094,.00142] and −.00005 [−.00192,.00182]. Identity minus candidate
  gives .00209 [−.00445,.00863] and −.00473 [−.01623,.00677]. These
  differences have no prespecified equivalence margin. Only the candidate
  has its own exact matched shuffle in this E1 comparison.
* The simple [identity model](../../mechanisms.py) predicts the active
  root gap by multiplying the previous gap by 1−1.5/(6+5j) at step j
  starting from one. The expected cumulative gap averages .75 times each
  pre-step gap, since the birth flips with probability .125. This gives
  active .05535→.03233 and cumulative .05928→.03464 from g6 to g7.
  Candidate means are .05541→.03244 and .06074→.03485. This close
  descriptive fit makes noisy inheritance a useful baseline. It cannot
  exclude direct topology effects, especially under [targeted interventions](../next-decision-M-active-boundary/README.md).

## Power and next decision

The [design](DESIGN.md) and [parameters](design.json) were frozen at
345e9b038de208e4e1d1df067c4dd0f10b35b5f8 before outcome access. The native
CLI always emits a placeholder POWER_UNAVAILABLE_INCOMPLETE_PILOT. Retain
that raw field for provenance. Use the independent [simulation](power.json)
with [documented method](../next-decision-Q-empirical-power/PROTOCOL.md).
Both sizes passed all four continuous criteria in 10,000/10,000 outer samples
each using 10,000 inner replicates, empirical centered residuals, H1 centered
at zero, H2=.12 and assumed eligible G1 probability .90 per arm.

| n per pool | G1 minimum per arm | Joint power bounds under this scenario |
|---|---|---|
| 32 | 29 | [0,.60031], below 90% even at the upper bound |
| 99 | 79 | [.99400,.99930], feasible conditionally |

The gate rate dominates. At p=.80 for even one arm the n=99 upper bound
falls to .57932 (binomial tail ≥79). Eight histories cannot settle that rate.
These endpoints do not establish the minimum n or authorize either pool.
The registered .10 boundary retains its [power limitation](../next-decision-Q-power/README.md).
Before release, document an alternative above the floor separately and test
rate uncertainty, nonzero H1 gaps, resource costs and held-out capacity.
Keep 51/52 sealed.

The highest-value mechanistic test pairs candidate, balanced and identity
with each rule's own exact and age-stratified shuffles on common fresh
histories. Freeze a difference of paired F64 benefits and an equivalence
margin before data access. Require replication of both roots and track
rank-16 share. A benefit common to identity would support inheritance and
ordering as a simpler explanation. Only a residual specific to neighbour
copying after age control would support that added mechanism. The [E3 specification](../../E3-H3-READOUT-SPEC.md) uses K+, K− and K0. Review
existing E3 controls before commissioning new measurements.

## Reproduction

From this directory in a Git clone containing the freeze commit run
`bash replay.sh --power` or `bash replay.sh` for the native and secondary
reports alone. [Replay](replay.sh) extracts the pinned dependencies and E1
data into a disposable directory and compares outputs, excluding only time
and peak memory from the power comparison. [Manifest](SHA256SUMS).
The initial sparse tree lacked materialized state and returned 832 PENDING,
so that output was rejected. Incomplete dependency exports also failed
closed. Extracting the pinned sources, tests, ledger, states and 80 data
directories fixed the issue. Git pack windows are limited for the 3 GiB cap.
No changes to frozen workers or running supervisors.
