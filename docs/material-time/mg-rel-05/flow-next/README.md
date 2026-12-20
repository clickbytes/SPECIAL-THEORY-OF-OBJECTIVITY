# MG-REL · Three-agent field guide

**Start with one question per agent.** Why do some long links slow relaxation? Can we predict how much of a graph's past survives? Does a single time factor work across distinct processes?

[Four-page atlas](output/pdf/atlas.pdf) · [Complete dependency graph](all.md) · [Coordinator card](Q.md) · [Machine-readable plan](plan.json) · [Evidence manifest](SHA256SUMS)

20 December 2026. NEXT-96 is a dispatch plan after [PR 96](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/96). No new seed, inference, production worker or holdout has been released. Agent names below apply within NEXT-96 only. The [earlier staffing record](../THREE-AGENT-COORDINATION.md) assigns C to coordination and D to audit. Here Q coordinates, A studies geometry, B handles memory and independent statistics, and C handles dynamics. Existing queues and their owners stay unchanged.

## Give each agent one card

| Owner | First assignment after Q0 | First file to return | First decision |
|---|---|---|---|
| [A · Geometry](A.md) | Rebuild REC05 histories 12 and 20 for both initial tags | `A/A1/pairs.csv` | Can a long link slow the slowest mode even when it bypasses bridges? |
| [B · Memory](B.md) | Verify the analytical laws by deleting edges on small graphs | `B/B1/law-check.json` | Do the measured and derived definitions of a cut agree? |
| [C · Dynamics](C.md) | Check three propagators on known graphs | `C/C1/fixtures.json` | Can the implementation distinguish different time scales? |
| [Q · Coordinator](Q.md) | Verify the intake, active services and resource headroom | `Q/Q0/intake.json` | Which tasks have complete input receipts? |

Q assigns at most one task at a time to each of three agents. A finished task returns to Q for review. B3 and B4 can both become eligible, so Q queues them on B in that order unless the resource window favors the lighter review. Agents use separate versioned output roots, for example `runs/NEXT-96/<revision>/A/A1/`. The cards give paths relative to that revision. No agent writes another owner's files. A review of another agent's artifact uses a new file under the reviewer's ID.

## First round in parallel

1. **A checks the counterexamples.** Use [the exact sign certificate](../deduction/transport/certificate.json) as a check after reconstruction. Compare both roots at g3, g4 and g5. Hold endpoint roles, degrees and future births fixed in passive replay. The observed exceptions are diagnostics selected from existing data.
2. **B checks a quantitative prediction.** Use [the recurrence](../deduction/transport/PROOFS.md) and [the numerical targets](../deduction/transport/laws.json). M counts edges and B counts bridges. For a bridge, u and v are the sums of vertex degrees on the two sides before deletion. U is the expected number of separating bridges for two independent degree-weighted vertices. Z sums (u+1)(v+1) over bridges. From REC05 g3 the expected long-minus-short differences in U are −7.66484 at g6 and −10.96762 at g7. Conditioning on g5 would change the forecast. These are expectations over new continuations, with no numerical prediction for the gap itself.
3. **C prepares a falsifiable clock comparison.** Check discrete random walks, continuous diffusion and waves separately. On synthetic controls, fit a time factor using one process and predict the other two without new curve-specific rescaling. A single slow eigenmode can change while average returns remain close. Include both measures, known equal and unequal time factors, and quantify numerical error before interpreting disagreement.

## How results move

* **Three distinct approvals.** B1 supplies the cut definition to A3. C2 gives resource costs to Q1 and Q2. A3 may fail while Q2 and Q3 proceed. Q1 releases only the approved geometry study, Q2 only conditional continuation, Q3 only clock calibration. Each requires a versioned protocol and an input manifest. No consultation of new gaps during graph selection.
* **Distance versus bottlenecks.** At A3 seek the same 20 deleted slots across 2–4, 5–9 and ≥10 original hops, preserving tags, endpoints, simplicity and connectivity after each switch. Describe support separately at 10–19 and ≥20 where feasible. Treat empty strata as evidence about feasibility. Compare distances at similar Z and different Z within bands using a frozen selection rule. Define eligibility without outcome scores. Three bins alone cannot locate a threshold. A4 includes active, passive, untreated, common-rank and common-quantile controls. B4 challenges the proposed mechanism before Q4 seals g6 forecasts. A5 compares observed g6 scores. C must freeze its calibration before viewing transferred outcomes.
* **Memory.** Q2 and B3 operate on a separate namespace of control continuations. Compare predictions with uncertainty at the correct conditioning level. Shared slots and untreated births must agree across arms. A failure is an audit event. Simulations from one g3 start do not create more independent histories.
* **Common clock.** Q3 and C4 must establish sensitivity on reference problems. C5 needs the approved g6 graphs. A common time factor earns support only if the held-out processes meet frozen error margins and uncertainty criteria. Compare with no scaling and separate factors. A failure leaves the geometry evidence intact.
* **Later experiments.** Q5 reviews independent findings even if unfavorable. A6 compares local, target-free growth with simpler controls. C6 separates growth events, probe time and integrator steps. B6 locks predictions and hashes before Q6. A7, C7 and B7 then separate blind generation, measurement and scoring. Q7 may leave quantum simulation unperformed. A8, C8 and B8 require a separate release with a defined operator, conservation checks and classical controls. No physical clock or quantum interpretation follows automatically.

## Evidence contract and failure handling

Each task returns its named file and a sibling `receipt.json`. Include the task ID, revision, owner, input hashes, protocol and code revisions, seed identities or a deterministic marker, exact invocation, output hashes, resource use, observed counts, missing IDs, tests, uncertainty, limitations and the next safe action. Write atomically. Preserve previous attempts. Q verifies the files and all direct dependencies before recording a status.

| Execution status | Meaning |
|---|---|
| Unlisted | Waiting for inputs or eligible for review |
| RUNNING | Assigned to the owner, with one active writer |
| ACCEPTED | Q verified the complete receipt and required inputs |
| HELD / BLOCKED / REJECTED | Withhold dependent work and record the reason |

A valid negative scientific result can receive ACCEPTED. A missing required comparison cannot. A rejected release does not unlock any dependent task. Keep the original estimate, uncertainty and failure rule if a redesign is necessary. A revised plan uses a new revision and fresh inference seeds after outcome-dependent changes. Partial publication by Q is always available, even if Q8 is never reached. For any failed audit, quarantine affected artifacts and work on independent tasks. Record unresolved measurements in [NEXT_RUN](../NEXT_RUN.md).

For a new confirmatory comparison follow the [protocol](../PROTOCOL.md) and [power plan](../E1-PRIMARY-POWER-PLAN.md). Use at least 32 new paired confirmatory histories and a separate blind pool of at least 32. Require power sizing before unsealing, targeting 90% power and 5% family error. Pair roots, sizes and perturbations within each history. Use at least 10,000 paired block resamples, simultaneous intervals and raw and Holm-adjusted tests. A null result alone cannot establish equivalence. Q independently checks B's own calculations. Preserve the H1–H7 and U0–U4 decisions separately from exploratory shortcut and clock tests.

## Existing work continues separately

The [MG4 window](../window-evidence/history-1797792170023306742.json) at 18:43 UTC had 453 of 1,984 left. The [MG5 window](../window-evidence/pilot-1797792355395131456.json) at 18:48 UTC had 6,138 of 17,680 checked without errors. Its 11,542 outstanding tasks comprise 201 E1 depth, 2,957 E4 growth, 704 E5 growth and 7,680 shared probes counted once. These numbers are pinned operational summaries. Q0 checks live counts again.

Q alone checks `systemctl --user status mgrel839-{history,pilot}.service --no-pager` and follows [the existing window procedure](../WINDOWS-839.md). Never start a competing scheduler. Preserve the three-worker MG4 limit, one BLAS thread and 3 GiB virtual memory per worker. Three agent slots do not imply three extra simulations. Admit scratch work only after checking shared CPU, RAM and disk headroom. Keep sparse methods and CPU FP64 checks. No paid resources. Benchmark before g8 or g9. A blocked large size remains visible.

Q records progress every 30 minutes and after each stage. Append [findings](../../../../FINDINGS.md), update the [project summary](../../../material-time.md), hash evidence, run validators and reproduce on a clean copy before pushing and merging into main. Preserve local changes and the native scope of every existing release.

## Validate and inspect readiness

Run from this directory. The status reader is advisory. It never writes a ledger, launches a worker or validates an actual release signature.

```bash
sha256sum --quiet -c SHA256SUMS
python dispatch.py
python -m pytest -q test_dispatch.py
python dispatch.py --state example-after-intake.json
```

With no state only Q0 is eligible. The [example](example-after-intake.json) is synthetic and shows A1, B1 and C1 after an accepted intake. A live status map belongs to Q outside this plan. Rebuild the Markdown graphs with `python dispatch.py --write` after a reviewed plan revision. Regenerate the PDF with `python render.py` using ReportLab 5.1.3 and Lato fonts under `/usr/share/fonts/truetype/lato`. The atlas is a navigable overview. The validated plan lists every dependency.
