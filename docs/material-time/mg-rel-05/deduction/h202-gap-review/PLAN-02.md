# MG5-H202-OFFLINE-02 · matched g6 and independent volume controls

2026-12-31 UTC. Follow-up frozen while the first study is running. The
first g7 B0-base exact result is known and motivated this question. This is
a targeted pilot diagnostic using the same h202 growth histories. It is
neither independent evidence across histories nor a new confirmation pool.

1. For each of the eight cases in PLAN.md, take its g6 snapshot with the
   same family, history, kernel, grammar, root and tag. Expect g6 size
   37,326 and 46,656 edges. Require canonical graph, file and pairing
   checks as in the g7 diagnostic. Use [the same H4 cutoff](../../PROTOCOL.md).
   No solver or production dispatch at g6.
2. Compute the exact ball sums at 8, 16, 32, 64 via propagation of up to
   64 distinct source bits per pass in the original undirected graph.
   At g7, check equality against every complete scalar BFS sum and verify
   every reported lower bound and grid decision. Check bit results against
   exact path, cycle and complete-graph answers, including a partial final
   batch and equality at the cutoff. The bit method may report a hold
   after 180 s per graph. A discrepancy invalidates the affected decision
   pending review. Keep any earlier scalar timeout visible.
3. For each case compute the existing 32-source volume sample using the
   unmodified native seed and ball-count implementation at both g6 and
   g7. Compare eligibility on radii 8 through 64 against the exact mean.
   Report every disagreement, no reseeding. The native sample is a
   diagnostic, with no ledger credit. Disturbed 10 graphs support static
   distances only under their metadata restriction.
4. Report all four possible transitions (fail/fail, fail/pass, pass/fail,
   pass/pass) and missing pairs. Expect at least one fail/pass as the
   denominator grows. Count a common four-radius window across all eight
   snapshots only when all eight pass. Never infer a scaling exponent,
   asymptotic transfer or universal law from a finite range check.
