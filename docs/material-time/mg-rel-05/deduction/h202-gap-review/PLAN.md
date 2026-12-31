# MG5-H202-OFFLINE-01 · prospective engineering and volume check

2026-12-31 UTC. Frozen locally before running any graph estimator. Input selection
follows [DRAIN-R4](../DRAIN-R4.md) at STO revision
`5220b139b6959369a3b0ad56db21306278891631`. The archive, prior h201 results and
the existence, metadata and file size of the first h202 graph are known. This
is a pilot diagnostic separate from production. It creates no native or R4
route, changes no state and opens no confirmation or blind sample.

## Fixed sample

Family 50, h202, candidate kernel, q=.50, a=b=.25, uniform edge, single edge,
TD and B, both roots 0 and 1, g7 paired base and 10 (eight graphs). Use the
archived graph snapshot only if its SHA-256 agrees with metadata and its
dimensions, task, generation and connectivity check out. Record identities,
checksums, failed inputs and holds. Derive paired source IDs on base before
applying them to 10. Check against the historical closed-100 routing census
if available. No assumption of fresh global route eligibility.

## Volume question

[H4](../../PROTOCOL.md) requires at least four successive dyadic radii starting
no earlier than 8 and uniform mean ball volume at most N/10. A necessary and
sufficient condition for this *radius count alone* on that grid is
10 times the sum over all sources of the integer closed-ball sizes at radius
64 at most N squared. Monotonicity gives both directions. Count in graph
hops on each undirected unweighted snapshot including the center. Independently
check tiny paths, cycles, and a dense case. Use exact breadth-first search,
allowing an early negative certificate when a lower bound exceeds the
threshold. A radius-32 ball of size s supplies s squared ordered pairs. A
prefix of source counts plus at least one pair per unseen source is another
valid lower bound. If a timeout intervenes, mark unresolved unless already
certified. Cap each volume computation at 180 seconds. Report each case and
whether all eight share the four radii. Expect perturbations to reduce the
usable range. Do not fit exponents, relax cutoffs or infer a failed physical
theory from a failed window.

## Solver and propagation checks

Compare the existing [R4 fast method](../next-dynamics-full-g7/FAST-EXECUTOR-PROTOCOL.md)
to its numerical N02 reference on the same snapshots. Require both native
numerical gates, overlapping accepted brackets and |R4/N02 - 1| at most
1e-7. Report candidate failures, fallback or hold separately. No exact
certificate follows. Test rejection of a deliberately corrupted receipt.
Measure heat mass and centered wave energy by the fixed corrected streamed
method, with the original baseline-paired source policy, reporting worst
errors. Flag errors above 1e-10 (heat) or 2% (wave) for engineering review.
These flags are local diagnostics only. Cap the paired solver and propagation
work at 180 seconds per graph. A missing dependency, invalid input or
unavailable check is a hold for that endpoint. No replacement history.
Expect numerical agreement under the stated controls.

No speed benchmark, full E5 production result, causal speed, physical scale,
universality or independent physics evidence is claimed. Preserve failures
and use the outcome to decide what further qualification is worth running.
