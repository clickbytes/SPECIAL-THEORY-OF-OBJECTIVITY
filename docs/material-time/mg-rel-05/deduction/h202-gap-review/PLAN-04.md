# MG5-PILOT-OFFLINE-04 · coverage of the available pilot

2026-12-31 UTC. Follow-up to PLAN-03. Both h202 and h203 range results and
some sampling diagnostics are known. Eligibility metadata for h201 and
h204–208 was checked, and historical h201 release reports are public to
the project. No additional graph measurements entered this plan.

1. Account for all 128 static cells in family 50, histories 201–208,
   g6 and g7, TD and B, roots 0 and 1, base and 10, candidate kernel,
   q=.50 and a=b=.25, uniform edge, single edge. Reuse h202/h203 only
   once. Process other histories in the order h204, h201, h205–208,
   g6 then g7 and B before TD within each. Allow two single-thread jobs.
2. Keep the same frozen revision as PLAN.md. This is a read-only
   examination of released pilot growth snapshots. Require a COMPUTED
   native pilot growth receipt for the extra graphs and bind each
   snapshot and metadata to their archived digests. Cross-check the
   release ledger and the old census. Historical BLOCKED_GROWTH alone
   cannot qualify a snapshot. Later completed released growth at the
   pinned revision can provide a static input if its receipts verify.
   Historical PRIOR_OR_RESERVED allows static review only for the
   already published completed tranches. Do not open an active reservation.
   No dispatch, queue mutation, validation pool, blind C or confirmation.
   Record missing, blocked, reserved, failed and unfinished cells with
   reasons. Do not substitute histories.
3. Reuse PLAN-03 integer bit-frontier counts, origin-level consistency,
   native 32-source eligibility and 10,000 independent draws per sample
   size 32, 128 and 512 on each additional eligible graph. Keep the same
   seed construction with the actual history number. Hold after 180 s per
   graph or stop the larger run by 01:32 UTC. Preserve completed records.
   Validate bit totals against scalar BFS in at least one additional arm
   per available generation if time permits.
4. Predict more eligible cells at g7 than at g6 among available complete
   pairs. Report all four transition counts and incomplete cases. A single
   exception defeats the stronger all-pairs fail/pass pattern within these
   histories. Report conditional disagreement counts and distinguish
   false inclusion and false exclusion. No inference about the unobserved
   pilot remainder, transfer, exponents, blind outcomes or physical units.
