# Does local growth repair a perturbation?

These finite graphs do not establish active geometric recovery. Pairing the
random draws differently changes how far two trajectories appear to diverge.

## REC01 · Intervention and replay

[Design fixed at e5036266](recovery01/PROTOCOL.md) · [generator and
controls](recovery01/README.md) · [data](recovery01/observations.json) ·
[estimates](recovery01/analysis.json) · [independent audit](recovery_review01/REVIEW.md).

Eight independent histories, two roots, five arms and three snapshots
produced 240 observations without missing cells. At g3 either permute
the active tags or switch edges while retaining degrees. For each shock
let one branch grow normally and force the other to replay the future
motif choices of its untreated control at identical edge slots. This
comparison isolates the additional effect of responding to a changed
neighborhood under one specified pairing.

| Contrast | Mean | 98.75% paired interval | Raw p | Holm p |
|---|---:|---:|---:|---:|
| Topology error at g5, active minus replay | 0.00013 | −0.00931 to 0.01243 | 0.96875 | 1 |
| Memory mismatch at g5, active minus replay | 0.37294 | 0.31754 to 0.42941 | 0.00781 | 0.03125 |
| Topology error, active g5 minus g3 | −0.08120 | −0.16825 to 0.00938 | 0.07813 | 0.23438 |
| Memory mismatch, active g5 minus g3 | −0.01042 | −0.04841 to 0.03316 | 0.58594 | 1 |

The topology error compares ball volumes around the same 174 original
vertices to untreated growth. The normalized error fell from 0.43305 to
0.35185, but replay reached 0.35172. The unnormalized error grew from
760 to 2,226. The normalization changes with graph size. Neither the
active advantage nor the two-part recovery criterion was met. Under the
memory shock the topology initially matches exactly. By g5 its relative
error reaches 0.26937, versus zero with forced replay.

The large positive memory contrast compares disagreement of corresponding
edge tags, not a physical memory measurement. In the replay arm every
replaced slot loses its previous mismatch. With active copying, descendants
may continue to disagree. The [survival calculation](recovery_review01/REVIEW.md)
accounts for this mechanical effect.

## REC02 · Same growth probabilities, different pairings

[Design fixed at 0e19c81e](recovery02/PROTOCOL.md) · [implementation](recovery02/run.py)
· [estimates](recovery02/analysis.json) · [independent replication of the
calculation](recovery_review01/rec02_review.md).

On 32 fresh histories, hold the untreated path and initial tag permutation
fixed. Share either branch choices or the quantile of each arm's conditional
birth distribution. The latter minimizes disagreement at a given step.
The two constructions give exactly the same conditional probabilities for
each arm separately. The [rational check](recovery_review01/rec02_theory.py)
covers all 169 pairs of attainable local probabilities.

| g5 error | Shared choices | Shared quantile | Difference and 97.5% interval | Holm p |
|---|---:|---:|---:|---:|
| Tag mismatch | 0.33704 | 0.11225 | −0.22479 [−0.26404, −0.18501] | 0.000020 |
| Anchored geometry | 0.26266 | 0.23131 | −0.03135 [−0.04960, −0.01335] | 0.000450 |

Thus even the geometric distance between paired graphs depends on the
chosen coupling. The observed 22.48 percentage point change concerns the
measurement procedure. It cannot be interpreted as a change of the
single-graph growth rule. Independent code regenerated all 576 records.

## REC03 · Features of individual graphs

[Design fixed at ec00c5ab](recovery03/PROTOCOL.md) · [data](recovery03/observations.json)
· [estimates](recovery03/analysis.json) · [independent review](recovery03/REVIEW.md).

A third set of 32 fresh histories supplies 960 records. To avoid interpreting
pairing-specific path errors as population shifts, compare the mean of a
feature computed separately on each graph. The gap ratio exponentiates
the mean log difference. F64 is the fraction of vertices in small components
cut off by bridges, with cutoff 64 under the [native convention](recovery01/README.md).

| Active shock vs untreated at g5 | Estimate | 98.75% paired interval | Raw p | Holm p |
|---|---:|---:|---:|---:|
| Topology, gap ratio | 3.4012 | 2.9722 to 3.9102 | 0.000010 | 0.000040 |
| Topology, F64 difference | −0.00224 | −0.00505 to 0.00116 | 0.08738 | 0.17476 |
| Memory, gap ratio | 1.00676 | 0.97079 to 1.04379 | 0.64552 | 0.64552 |
| Memory, F64 difference | 0.01215 | 0.00555 to 0.01899 | 0.000050 | 0.000150 |

The topology gap and memory F64 contrasts pass the exploratory criteria.
With the same topology shock, replaying future untreated births still gave
a 3.3651 gap ratio. Direct inheritance of shortcuts is a plausible explanation.
The passive comparison is descriptive. The permutation raised F64 by
1.22 percentage points, without a resolved shift in the mean log gap.
Neither finding shows universal recovery or a physical length scale.

**Numerical correction REC03-C1.** A reviewer found floating-point tie loss
on the F64 lattice. The [first analysis](recovery03/initial-floating-ties.json)
gave raw p 0.087259 and adjusted p 0.174518 for topology F64. Recomputing
with integer vertex counts on the unchanged observations included 12 more
ties, with no change in decisions. The new implementation always counts
those ties. Sign tests assume null symmetry. Bootstrap coverage is nominal.
The three designs use separate histories. No confirmatory family was opened.

## Engine readiness and next falsification

The [two-worker rehearsal](engine08/README.md) preserved all 16 non-gap
digests through g6. [Two further waves](engine08/g7/repeatability.json)
through g7 matched all 20 graph and non-gap digests and gave identical
reported gaps. They used 164.04 and 170.64 seconds, with peak sampled
combined worker RSS of 1,509,300 and 1,568,064 KiB. These waves test
repeatability of the same solver on two training fixtures. A separate [generalized block iteration](engine08/g7/REVIEW.md)
matched all four g7 gaps within 1.69e−10 relative difference. [Rechecking all 240 REC01 graphs](recovery01/engine-check.json)
also matched the earlier two-shift gaps. Production remains unchanged.
Before switching, test admission and recovery against a versioned release and audit the applicable
memory reserve. Keep the existing frozen gap quarantine.

The next discriminating experiment should match the rewiring distance
distribution and compare local switches with long shortcuts. Measure the
gap after the shock and after further growth, with the same passive replay
and additional sizes. This would test whether the large gap ratio survives
without direct shortcuts. Hold the microscopic rule and degree sequence fixed.

## Replay

From a disposable checkout of this directory run
`bash replay_recovery.sh`. The script reruns all three experiments and
audits, outside the scheduler. For a fresh two-worker timing comparison
run the commands in [Engine 08](engine08/README.md), then run
`python engine08/g7/waves.py fast` twice, redirecting stdout to
`engine08/g7/wave1.json` and `engine08/g7/wave2.json` respectively.
Run `python engine08/g7/compare.py` to verify parity. Timing and memory
measurements vary. [Evidence hashes](RECOVERY.sha256) are relative to
this directory and apply to the archived run.
