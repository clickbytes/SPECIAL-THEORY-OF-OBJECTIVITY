# Next run — retain the existing queue and staged scientific decisions

From the physics workspace, first inspect the two existing supervisors
and immutable source revisions. Do not start a second writer.

```bash
systemctl --user status mgrel839-history mgrel839-pilot --no-pager
git -C STO-MGREL05-worktree rev-parse HEAD
git -C STO-NEXT96-analysis fetch origin main
```

The operating procedure is [WINDOWS-839](../../WINDOWS-839.md) and
the campaign's [native NEXT_RUN](../../NEXT_RUN.md). Use a drained
snapshot for outcome readout, and preserve the original release.

To verify source evidence without executing a new production task,
from the relevant deduction directories run the documented replay and
SHA256 commands. The closed-window archival helper and read-only
audit prototype are [here](../next-decision-Q-archive/README.md)
and [here](../next-decision-Q-audit/README.md).

For E1, advance only once the authorized 832-task pilot is complete.
The native readout command is documented in
[E1 independent review](../../E1-G1-STATUS-INDEPENDENT-REVIEW.md).
The full empirical gate simulator takes that explicitly validated summary
and a frozen design file as described in
[Q-empirical](../next-decision-Q-empirical-power/README.md).
The result determines power feasibility, not task admission.

For the E4 identity control the finite moments and exact rank-test
method are [here](../next-decision-Q-urn/README.md). Candidate/other
structures require their own calibrated uncertainty.

For later passive geometry, verify the frozen predictions before
generating new targets. The reference design/replay and interval
admissibility are in [G-fresh](../next-decision-G-fresh/README.md)
and [G-cost](../next-decision-G-cost/README.md).

For the separately authorized E7 supplement, reproduce the eight
existing corrected observations and verify receipt IDs under
[N-supplement](../next-decision-N-supplement/CANDIDATE-READOUT.md).
Any broader pilot admission uses a reviewed distinct provenance manifest
and qualified snapshots, with no overwrite of native state. Numeric
and exact gap verification procedures are preserved in
[the N03-R2 readout](../next-decision-N-supplement/CERT-R2-READOUT.md).

No family 51/52 admission or GERG modification is part of this checkpoint.
