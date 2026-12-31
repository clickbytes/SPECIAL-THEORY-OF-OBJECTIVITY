# Which pilot graphs have four usable radii?

31 December 2026 · MG5-H202-OFFLINE-01/02 and MG5-H203-OFFLINE-03 · MG5-PILOT-OFFLINE-04 ·
[STO input revision](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/5220b139b6959369a3b0ad56db21306278891631)

**All 64 paired cases lacked a four-radius volume window at g6.
All 64 had one at g7.** This result covers the [candidate subset](#coverage-of-the-pilot)
of the released pilot across eight histories. The fixed 32-source
measurement made two false inclusions and one false exclusion. All
three appeared among already published R3 sample measurements.

This answers the finite range question in [DRAIN-R4](../DRAIN-R4.md).
[H4](../../PROTOCOL.md) also requires transfer tests for independent
exponents and normalized curves. Its original training sizes still
lack an adequate joint range. The outcome cannot establish common
scaling, a Lorentz cone or a physical length. The previous
[impulse study](../next-decision-E5-impulse/README.md) used different
histories and stopped at g6. Its failed windows remain in the record.

## Exact eligibility

For a fixed graph with N vertices let S(r) count **ordered** pairs at
distance at most r, including self-pairs. The uniform mean ball volume
V(r) is S(r)/N. Volume is nondecreasing. Thus four consecutive radii on
the registered dyadic grid starting at 8 are available if and only if
10 S(64) ≤ N². No regression or extrapolation is needed for this decision.

Each pair compares the same candidate history, grammar, initial tag and
snapshot label at two growth checkpoints. Family 50 uses q=.50 and
a=b=.25, a uniform edge update and a single initial edge. B0 means grammar
B with initial tag 0. Label 10 is the registered 10% edge intervention.
Its BLOCKED_TRANSFER metadata prevents extending the observation to
dynamics on a growing graph. The present comparison uses static snapshots.

Mean V(64), rounded for display. The exact integer totals determine each
decision. The g6 cutoff is 3,732.6 for N=37,326. The g7 cutoff is 22,395
for N=223,950.

| Case | h202 g6 | h202 g7 | h203 g6 | h203 g7 |
|---|---:|---:|---:|---:|
| B0-base | 7,195.3 | 10,621.8 | 13,883.1 | 13,045.0 |
| B0-10 | 6,766.2 | 10,260.4 | 12,677.0 | 12,394.7 |
| B1-base | 13,212.5 | 15,781.4 | 9,408.6 | 10,996.5 |
| B1-10 | 12,366.6 | 15,138.9 | 8,921.2 | 10,552.9 |
| TD0-base | 4,181.3 | 6,014.8 | 8,437.6 | 8,153.4 |
| TD0-10 | 4,185.7 | 6,083.3 | 8,359.7 | 8,166.9 |
| TD1-base | 9,140.4 | 10,773.3 | 4,499.4 | 6,604.1 |
| TD1-10 | 8,888.7 | 10,582.5 | 4,605.5 | 6,658.3 |

[Scalar BFS](balls.c) expands each source separately. The independent
[bit implementation](bitballs.c) advances up to 64 sources per wavefront.
A vertex records which origins reached it, so each ordered pair contributes
once. Both algorithms use integer counts, include the origin and use
different vertex orders. Tiny controls include paths, cycles, a complete
graph and N=1,290 on a cycle where equality must pass. Scalar and bit counts agreed at all
four radii in all 32 primary snapshots. Independent traversal of the 32
sampled origins also reproduced the native counts. The h202 solver and
volume results reproduced byte for byte in a second run.
[The bit-frontier wrapper](paired.py) initially failed a memory-layout
check on the tiny controls because the permutation was a reversed array.
A contiguous int32 copy fixed that interface before any bit measurements.

## How often does source sampling change the decision?

Among these 32 snapshots the fixed native sample classified
**h202 g6 TD0-base** incorrectly. Its sampled V(64) was 3,502.0625,
below the 3,732.6 cutoff. Across all 37,326 origins V(64) was 4,181.279,
above the cutoff. The mean is uniform over the frozen graph, so this
is a false inclusion for the range check.

The [sampling study](sensitivity.py) conditions on each fixed graph. Every
sample draws distinct sources uniformly without replacement. Draws are
repeated 10,000 times for each graph and size. The simulation compares
sample decisions to the integer all-source decision. The table shows
**numbers of errors per 10,000 draws** for h202 and h203 cells with at least one error.
[Per-cell records](sensitivity.jsonl) include pointwise 95% Wilson
intervals for Monte Carlo uncertainty. For a zero count the upper endpoint
is about 0.0384%. These intervals do not describe variation across histories.

| Graph | 32 sources | 128 | 512 |
|---|---:|---:|---:|
| h202-g6-TD0-10 | 512 | 7 | 0 |
| h202-g6-TD0-base | 530 | 4 | 0 |
| h202-g7-B1-10 | 5 | 0 | 0 |
| h202-g7-B1-base | 17 | 0 | 0 |
| h203-g6-TD1-10 | 52 | 0 | 0 |
| h203-g6-TD1-base | 116 | 0 | 0 |

Across h202 and h203 there were 1,232, 11 and 0 disagreements out of
320,000 simulated decisions per sample size. The extension below
demonstrates why a zero count on these histories cannot guarantee an
error-free decision for every pilot graph.

## Coverage of the pilot

The [extension](PLAN-04.md) covers the candidate subset of family 50,
all eight released histories h201–208 and the same two generations.
The 32 primary cells above enter the total once. Counts in the second
and third columns are graphs out of eight. Column four checks the
one fixed native sample per graph across the two generations. The
last three columns sum errors per 160,000 simulated decisions per
history at each sample size.

| History | g6 pass | g7 pass | Native disagreements | 32 | 128 | 512 |
|---|---:|---:|---:|---:|---:|---:|
| 201 | 0 | 8 | 1 | 6,972 | 5,026 | 2,955 |
| 202 | 0 | 8 | 1 | 1,064 | 11 | 0 |
| 203 | 0 | 8 | 0 | 168 | 0 | 0 |
| 204 | 0 | 8 | 0 | 2,210 | 292 | 1 |
| 205 | 0 | 8 | 0 | 1,609 | 92 | 0 |
| 206 | 0 | 8 | 0 | 5 | 0 | 0 |
| 207 | 0 | 8 | 0 | 1,933 | 137 | 0 |
| 208 | 0 | 8 | 1 | 2,770 | 165 | 0 |
| **Total** | **0/64** | **64/64** | **3/128** | **16,731** | **5,723** | **2,956** |

The 64 matched comparisons comprise 0 fail/fail,
64 fail/pass, 0 pass/fail and 0 pass/pass.
At g6 the exact means ranged from 4,031.291 to 16,223.557. At g7 they
ranged from 5,374.844 to 21,909.009. The denominator matters. Moving from
g6 to g7 multiplies the allowed volume by roughly six, and 57 of the
64 paired mean volumes actually increased. The change in eligibility
supplies no evidence of a phase transition.
The empirical sampling error rates across 1,280,000 simulated decisions at each
size are 1.3071%, 0.4471% and 0.2309%. Each graph receives equal weight.
Individual near-threshold risks can be much larger. The intervals for
every graph can be printed with `python -B pilot.py --intervals`.

| Native discrepancy | Exact V(64) | Native sample V(64) | Error |
|---|---:|---:|---|
| h201-g7-B0-base | 21,909.009 | 23,977.2500 | False exclusion |
| h202-g6-TD0-base | 4,181.279 | 3,502.0625 | False inclusion |
| h208-g6-TD1-10 | 4,233.696 | 3,662.9375 | False inclusion |

The pinned checkout contains completed native growth receipts even for
growth tasks recorded as blocked in the older census. For each extended case the
released task matches its ledger entry and the snapshot and metadata
match the completed output manifest. The [g6](../next-dynamics-full-g7/NATIVE-G56-400-READOUT.md)
and [h201 g7](../next-dynamics-full-g7/NATIVE-G7-SAFETY-READOUT.md)
historical prior routes refer to published completed tranches. The
extension uses static snapshots only. Separate scalar and native
sample checks also matched h204 B0-base and h201 B0-base at both
generations. [Archive verification](archive.py) matched all 58
published R3 radius-64 sample means available for these cells (50 g6
and eight g7), including the historical classification discrepancies.

The h201 g7 B0-base case is worth checking before relying on 512 sources.
Its exact volume was 21,909.009 against a limit of 22,395, yet the
historical sample gave 23,977.25. Simulated false exclusion counts were
4,224, 3,733 and 2,847 per 10,000 at 32, 128 and 512 sources. The
full count is particularly useful near this cutoff.

Use the all-source radius test as a companion diagnostic in future
pilots. Keep native sample outcomes and their prespecified rules
intact. Qualify an estimator on calibration fixtures before a new protocol
uses exact eligibility for inference.

## Numerical gap and conservation on h202

On the eight g7 snapshots the [fast solver](../next-dynamics-full-g7/FAST-EXECUTOR-PROTOCOL.md)
and N02 both passed their numerical gates. Every accepted interval pair
overlapped. The largest relative gap difference was 9.85 × 10⁻¹⁰.
All eight corrupted count receipts were rejected. There were no fallbacks.
Both solvers share numerical infrastructure, so agreement cannot exclude
common error. These are numerical brackets without exact large-graph
certificates. The extension covers volumes only.

The streamed heat and wave diagnostic used the same three baseline
vertices within each pair. The worst relative heat mass error was
6.67 × 10⁻¹⁶ or less across 120 readings. The worst centered relative
wave energy error was 1.073% or less across 720 readings. Each passed
the local review thresholds. These are fixed-graph integration checks.

### Exploratory response after seeing the first pair

| Case | Change in V(64) | Change in normalized Laplacian gap | Numerical envelope for gap change |
|---|---:|---:|---:|
| B0 | −3.402% | +0.353% | +0.333% to +0.374% |
| B1 | −4.071% | −9.621% | −9.639% to −9.602% |
| TD0 | +1.139% | +0.739% | +0.718% to +0.760% |
| TD1 | −1.771% | +2.322% | +2.301% to +2.343% |

The edited-to-base ratio minus one uses the fast estimate. The envelope
uses the outer limits of both numerical brackets and rounds outward.
In B0 and B1 the mean count inside 64 hops declined, while the slowest
relaxation rate changed in opposite directions. The sign of this volume
change alone therefore fails as a sign predictor in these cases. No
population frequency or causal attribution to root choice follows.

## Record and scope

- [First plan](PLAN.md) froze the eight h202 g7 cases before computation.
  [Follow-up](PLAN-02.md) added g6 after seeing the first g7 pass.
  [Replication](PLAN-03.md) chose the next complete pilot history from
  census metadata before inspecting its graphs. All freezes were local
  within this campaign, without external timestamp certification.
  [Extension](PLAN-04.md) followed the second history results. See the [scheduling addendum](SCHEDULE.md).
- [Input and solver receipts](results.json), [paired counts](paired.json),
  [Monte Carlo records](sensitivity.jsonl), [extended records](extra.csv)
  and [checksums](SHA256SUMS)
  retain the distinction between exact graph counts, numerical checks
  and conditional simulation. Each history is one growth block. Its
  arms and repeated samples are dependent for scientific inference.
- [Release reconciliation](ledger.py) checks hashes of the two frozen
  ledgers and status summaries. There are 17,680 distinct IDs. The source
  audit reports 9,450 computed and 8,230 pending, which reconcile as
  550 growth tasks and 7,680 shared E5/E6/E7 probes. The initial arithmetic
  omitted 64 growth IDs shared with E1/E2/E4 and failed its subtotal check.
  The correction includes those IDs once. This does not re-audit each
  native state file.
- The [historical census](../next-dynamics-full-g7/ROUTE-TRANCHE-ENGINE.md)
  marks the h202/h203 g7 cases deferred. Snapshot and graph hashes, dimensions,
  pairing and connectivity were checked. The production route registry
  was left unchanged. A future dispatch requires fresh admission review
  across both engines. No credit accrues to the native pilot or R4 queue.
  Confirmation and blind pools were untouched.

## Reproduce

Use the full pinned STO data tree with this directory added. Linux,
Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, a C11 compiler with GCC builtins
and one BLAS thread were used. The runtime versions differ from the
original R4 calibration. The engine digest matches its pinned value
when comparing under the old version labels. The actual digest is
recorded in results.json. Run from this directory. The long commands
write fresh outputs outside the evidence directory.

```bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum -c SHA256SUMS
python -B ledger.py
python -B check.py
python -B summary.py
python -B pilot.py --intervals
python -B archive.py
work=$(mktemp -d)
nice -n 10 python -B replay.py > "$work/results.json"
nice -n 10 python -B paired.py > "$work/paired.json"
nice -n 10 python -B sensitivity.py > "$work/sensitivity.jsonl"
nice -n 10 python -B extend.py > "$work/extra.csv"
python -B pilot.py --extra "$work/extra.csv" --primary "$work/sensitivity.jsonl"
python -B check.py "$work/results.json" "$work/paired.json"
python -B summary.py "$work/sensitivity.jsonl"
python -B crosscheck.py "$work/paired.json"
python -B crosscheck.py "$work/sensitivity.jsonl"
python -B crosscheck.py "$work/extra.csv"
python -B -m pytest -q ../../tests/test_scaling.py
cd ../next-dynamics-full-g7
python -B -m pytest -q test_fast_executor.py test_coverage.py
nice -n 10 python -B fast_small_controls.py --output "$work/small.json"
```

All 24 native tests passed (20 scaling, four mapping and solver controls).
The pytest environment emitted a plugin deprecation warning.
The small solver controls resolved five of six cases.
The two-vertex sparse candidate was held because it requested two
eigenpairs at dimension two. Of 100 inertia control calls, 47 resolved
and 53 were held. No resolved count was wrong.
