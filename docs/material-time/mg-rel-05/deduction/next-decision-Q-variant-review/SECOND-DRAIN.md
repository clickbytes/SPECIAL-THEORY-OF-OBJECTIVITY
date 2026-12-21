# Second corrected live recovery drained audit

21 December 2026, 01:02 CET. The mgrel839-growth-recovery-v2 transient unit started at 00:56:06 and its native startup dependency recovery logged reopened=0 at 00:57:28. All three archived triangle shuffle validator failures recovered at 00:58:33–34. The native drained full audit finished at 01:02:09 and the unit exited inactive/dead with Result=success, ExecMainStatus=0. All state comparisons below completed by 01:02:42 before subsequent admission.

| Archived scope | Transition | Count |
|---|---|---:|
| First receipt | FAILED→COMPUTED | 44 |
| First receipt | BLOCKED→PENDING | 590 |
| First receipt | BLOCKED→COMPUTED | 15 |
| Second receipt | FAILED→COMPUTED | 3 |
| Second receipt | BLOCKED→PENDING | 30 |

The canonical root recovery_compare script passed against both archived receipts, verifying the recovered native manifests, unchanged original artifacts where present, real four trap artifacts on each recovered growth task and preserved original blocked-state archives. First and second blocked sets overlap, so their counts must not be added as independent tasks.

An independent read-only scan of every canonical native state filename and ID hash found exactly 9,450 COMPUTED state files and no other canonical status. The native drained audit covers 17,680 released tasks, of which 8,230 remain pending (absent canonical state). No actual FAILED or BLOCKED state remains, and no stranded dependency block remains. The recovery scopes did not complete the entire campaign. No native service or state was edited by this review.

Evidence:

- [First receipt comparison after second drain](second-drained-first-receipt.json)
- [Second receipt comparison](second-drained-second-receipt.json)
- [Canonical state scan and native startup/drain events](second-drained-state-audit.json)

All three receipts capture this specific drained state, not the status after later admissions.
