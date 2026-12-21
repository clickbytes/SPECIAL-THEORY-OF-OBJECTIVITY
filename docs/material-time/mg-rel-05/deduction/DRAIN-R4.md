# MG-REL checkpoint · 21 December 2026

Universal geometry remains unresolved for local growth, while the matched synchronous A/B counterexample rules out the broader common exponent claim.

## What changed

| Ledger | Verified outcome | Boundary |
|---|---|---|
| [Native pilot](../campaign-status.json) | 9,450 computed of 17,680, 8,230 pending. [Audit](../campaign-audit.json) and [independent drain](next-decision-Q-variant-review/SECOND-DRAIN.md) agree. | 550 growth tasks and 7,680 original probes remain. No failed or blocked state at drain. |
| [First recovery](next-decision-Q-variant-review/FIRST-DRAIN.md) and [second recovery](next-decision-Q-variant-growth/README.md) | 44 original failures and three later triangle failures recovered. The first 605 blocked tasks ended as 590 pending and 15 computed. | The second set of 30 blocks overlaps the first. Recovery preserves earlier failure evidence. |
| Corrected R3 on [low](next-dynamics-full-g7/NATIVE-400-READOUT.md), [medium](next-dynamics-full-g7/NATIVE-G56-400-READOUT.md) and [large](next-dynamics-full-g7/NATIVE-G7-SAFETY-READOUT.md) graphs | 400 + 400 + 32 = 832 full measurements, 416 paired source sets, all numerical gap brackets available. Maximum absolute heat mass error 8.88e-16. Centered wave energy deviation at most 1.14%. | Separate results on 100 archived growth inputs at 9cdddebab1aafc25481d3100848998ae7608b92e. No original probe credit. The largest sample covers h201 only. |
| [R4 calibration](next-dynamics-full-g7/FAST-EXECUTOR-READOUT.md) | 24/24 overlapping numerical intervals. Maximum relative gap difference 3.95e-10. Eight g7 comparisons took 2.79–3.25 s versus 12.66–15.03 s for the gap step. | Single history, uniform edge. Zero R4 production routes. No exact large-graph certificate or whole-run speed ratio. [Memory caveat](next-dynamics-full-g7/MEMORY-MEASUREMENT-NOTE.md). |
| [Routing](next-dynamics-full-g7/ROUTE-TRANCHE-ENGINE.md) | 832 prior routes, 168 deferred g7, 6,680 without growth inputs in that snapshot. | Snapshot eligibility differs from current native queue status. Rebuild the census against newly archived inputs before admission. |

The [engineering matrix](next-dynamics-full-g7/MATRIX-READOUT.md) retains the allocation failure and timeout. Corrected triangle jobs finished within the cap and matched 999 comparable propagation values exactly. The reference gaps remain unavailable. Improved numerical conservation increases confidence in the implementation. It cannot establish physical propagation speed, criticality or a dimensional scale.

## Interpretation and next decision

The [geometry review](next-decision-G-rare/GEOMETRY-LANE.md) distinguishes a global counterexample from the unresolved local scaling test. The pilot has no qualifying joint volume-growth window. The [rare forecast](next-decision-G-rare/README.md) found two reversals among six negative predictions and missed another reversal. Better continuous prediction does not justify a sign classifier. The historical 1,984/1,984 depth records remain separate from this pilot.

Prioritize a paired check on eight previously unused h202 g7 candidate routes across TD/B, both roots and base/10. Require a reviewed manifest, exclusion across both engines, paired sources, numerical interval and conservation checks, with explicit fallback or hold. This is a proposal only. Keep the confirmation and blind pools closed. For scientific discrimination, obtain a valid volume-growth range before claiming local transfer.

## Recheck from docs/material-time/mg-rel-05

Use a full checkout with data and state directories. The release manifest is essential. The original ledger alone has 9,360 completed records. The addendum supplies 90 more. The one-pass audit in deduction/next-decision-Q-audit/audit_once.py checks the same released union.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python campaign.py audit --release-manifest PILOT-RELEASE.json
python campaign.py report --release-manifest PILOT-RELEASE.json
cd deduction
sha256sum -c DRAIN-R4.sha256
(cd next-decision-Q-variant-review && sha256sum -c FIRST-DRAIN.sha256 SECOND-DRAIN.sha256)
cd next-dynamics-full-g7
sha256sum -c EXECUTOR-EVIDENCE.sha256 NATIVE-G56-FULL-EVIDENCE.sha256 NATIVE-G7-SAFETY-EVIDENCE.sha256 FAST-EXECUTOR-EVIDENCE.sha256 FAST-SMALL-R2-EVIDENCE.sha256 MATRIX-EVIDENCE.sha256 ROUTE-TRANCHE-ENGINE.sha256
python -m pytest -q test_*.py
```

The original ROUTE-TRANCHE.sha256 binds the earlier planner and tests at ed0093fc47320083d5cde6b8c76b1cc1967d98ca. Verify it in that revision. The engine-aware manifest above supersedes it for current code. Recovery evidence is pinned at 5c40d9b2c63cf0f4b4048001e5940ae691501f49, routing at 71899082513b27b727b98dbb68f5783a7c326737 and dynamics at c7c403fd85.
