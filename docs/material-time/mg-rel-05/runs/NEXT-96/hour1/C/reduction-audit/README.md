# Inertia audit · A numerical count can be wrong near a pivot

Two exact counterexamples invalidate unconditional reliance on the
original numerical guard. The independent small-graph checks confirm
the mathematical reduction. The isolated v2 guard withholds those two
answers, at the price of more unresolved near-pole queries. All recorded
large graph brackets passed the endpoint checks below. **Do not release
this solver to production on this evidence.**

## Identity and counterexample

The [original reduction](../../Q/spectral-reduction/PROTOCOL.md) forms
D−A−tD by summing a block with diagonal 1−t and off-diagonal −1 for
each edge. Congruence by D^(−1/2) gives the normalized Laplacian minus
tI. Eliminating a nonsingular interior block is a second congruence,
so negative counts from pivots and the final reduced matrix add.
A zero scalar pivot may occur in an invertible matrix. A numerically
ambiguous count cannot identify an eigenvalue.

[Exact controls](small.py) construct the full matrix at each binary64
threshold as an integer matrix by multiplying by the positive denominator.
The Schur step multiplies by the absolute pivot and divides out positive
common factors. When no nonzero diagonal remains, changing one basis
vector to the sum of two linked ones supplies a diagonal pivot, unless
the residual matrix is zero. This uses arbitrary precision integers.
Dense FP64 eigenvalues cross-check the coarse threshold grid.

A single D patch with slot 0, tag 1 and cutoff 0 has spectrum
0, 1−1/√3, 1, 1, 1+1/√3, 2. Indeed the antisymmetric middle-vertex
combination gives eigenvalue 1. The symmetric adjacency quotient is a
five-vertex path with every edge weighted 1/√3. For threshold p/q,
the integer 3(p−q)²−q² distinguishes the two sides of each irrational
root exactly.

| Threshold as FP64 | Integer above | True count below | Original | Scaled pivot | v2 |
|---|---:|---:|---:|---:|---|
| 0.4226497308103741 | 149607477845505227 | 1 | 2 | 5.32e−16 | Held |
| 1.5773502691896257 | −587556922996717 | 4 | 5 | 1.34e−16 | Held |

Both pivots pass the original 128 × long-double epsilon (1.39e−17 on
this host). The final reduced eigenvalue test alone failed to catch
the accumulated error. These are threshold counterexamples. Neither
shows a wrong published g6 or g7 gap. An additional [K2 regression
test](test_guard.py) identifies an unverified initial upper endpoint.
On a graph with just one edge the positive eigenvalue is exactly 2,
so the original upper endpoint is singular. v2 refuses this bracket.

## Guarded v2 and costs of abstention

[GuardedReducer](guard.py) builds a private variant of the original
[C++ kernel](../../Q/spectral-reduction/elimination.cpp). It checks
array types, lengths, slots, tag range, cutoff graph and thresholds
before the foreign function call. The added scaled pivot floor is 1e−12.
At the final dense step the relative tolerance is the larger of 16n
times binary64 epsilon and 128 times long-double epsilon divided by
the smallest scaled pivot. This is a sensitivity heuristic. It gives
no bound on accumulated forward error. The scratch limits on cutoff
and event count keep out-of-scope allocations out of this adapter.
The original Q files and production workers are unchanged.

All three-event histories were enumerated (528 slot/type sequences,
396 mixed). Across 17 thresholds from 0 to 2 in eighths and three
cutoffs there were 26,928 attempted counts. Of the 8,976 graph-threshold
pairs, 435 had multiplicity at least two at the threshold. On both
versions all 4,392 singular calls were held. Both versions returned
21,379 correct regular answers and held 1,157 more. Every one of 528
nonzero-cutoff gap searches had both endpoint signs verified by exact
integer inertia. Maximum midpoint discrepancy versus dense FP64 was
4.37e−8 relative or less.

| Stress set | Version | Correct | Held | Wrong |
|---|---|---:|---:|---:|
| 346 singular-adjacent queries | [Original](small.json) | 79 | 265 | 2 |
| Same queries | [v2](v2-small.json) | 24 | 322 | 0 |
| 1,440 four-event queries | [Original](stress.json) | 1,353 | 87 | 0 |
| Same four-event queries | [v2](stress.json) | 858 | 582 | 0 |

The second [stress set](stress.py) uses 32 four-event templates at
offsets from 0 through ±1e−8 around selected interior and full levels.
The offsets are near floating-point estimates. Expected signs are
computed on the actual binary threshold. The stress mix deliberately
concentrates near singularities. It cannot estimate a deployment failure
rate. v2 responds to observed failures, so these checks are regressions.

## Large graphs and performance

[Original assisted benchmark](../../Q/spectral-reduction/assisted-result.json)
and [audit](large.json) cover 12 g6 graphs (ARC-C2 histories 1, 12, 20)
and eight g7 graphs (B3 repeat zero, histories 12 and 20), both roots
and arms. Both recorded methods' final endpoints were recounted using
long double. All 40 brackets passed and contained the corresponding
two-shift reference strictly. For g6 h1 and g7 h12, root 0 and both arms,
the [independent check](large.py) regenerated graphs and solved the
generalized eigenproblem by block inverse iteration with deflation.
It used edge-difference energy for the final quotient. The four estimates
were inside both numerical brackets and differed from the references
by less than 8.40e−10 relative.

[v2 endpoint checks](v2-large.json) include these 40 and all 128
[original g6 records](../../Q/spectral-reduction/result.json). There
are 168 bracket records, **136 distinct graphs**. Each lower count was
one and each upper count at least two. The smallest endpoint scaled
pivot was 0.00990 approximately. Four complete guarded searches from
[0,2] passed. [Guarded assisted reruns](assisted-v2.json) also passed
all 20 cases without expansion or fallback. Maximum discrepancy was
4.54e−8 relative. These are numerical validations against references.

| Size | Two shifts, median s | Long double, median s | Assisted, median s | Median paired speed ratio | Total speed ratio including growth |
|---|---:|---:|---:|---:|---:|
| g6 | .304 | .327 | .193 | 1.57 | 1.40 |
| g7 | 2.096 | 1.722 | .870 | 2.39 | 1.81 |

The table recomputes Q's original timings. Total cost adds each shared
triplet's growth time once across its two arms. The separate low-priority
v2 run took medians .215 s and 1.235 s with .741 s for compiling both
reducers. Different load and scheduling prevent a direct overhead estimate.
The v2 times include input validation and bracket search, excluding a
redundant post-run recount. Single measurements on a small selected set
of related graphs do not establish throughput for another workload.
The method returns a scalar gap, with no eigenvectors or projector data.

## Guarded v3 with symmetric block pivots

[The v3 adapter](pivot.py) replaces only the interior pivot strategy
in a private build. [Its kernel](pivots.inc) uses the largest interior
diagonal if that diagonal magnitude is at least half the largest
interior off-diagonal magnitude. Otherwise it pivots on the largest
off-diagonal pair. Permutations affect both rows and columns. Terminals
remain fixed. In the block case the determinant is negative because
the off-diagonal dominates both diagonals. The block contributes one
negative pivot. Its smaller absolute eigenvalue is bounded below by
the off-diagonal magnitude minus the largest diagonal magnitude.
We apply the same relative guard to that lower bound and retain v2's
final numerical check.

| Query set | v2 held | v3 held | Incorrect v3 answers observed |
|---|---:|---:|---:|
| [Regular coarse grid](v3-small.json), 22,536 | 1,157 | 8 | 0 |
| Singular coarse grid, 4,392 | 4,392 | 4,392 | 0 |
| First near-pole set, 346 | 322 | 307 | 0 |
| [Four-event stress](v3-stress.json), 1,440 | 582 | 597 | 0 |

All 528 gap brackets also passed exact endpoint checks. v3 handled
many artificial zero scalar pivots on the regular grid, but held 15
more queries on the four-event stress set. Neither set proves a sign
guarantee beyond these inputs. The two original counterexamples remain
held. [Large recounts](v3-large.json) passed all 168 recorded brackets
and four complete g6/g7 bracket searches. The [paired assisted timing](paired.json)
on g7 history 12, both roots and arms, used v2 first on root 0 and
v3 first on root 1. Both shared the original double proposal strategy.
Median solve time was 1.810 s for v2 and 1.771 s for v3. This four-case
check at low priority cannot establish a speed advantage. Prefer v3
as a research candidate when scalar pivots block counts. Retain the
held status wherever the numerical guards do not resolve the sign.

## Direction

Keep a separate research adapter with explicit holds and an independently
checked sparse fallback. Any assisted search must validate both endpoint
counts in guarded arithmetic, including when its provisional estimate
looks accurate. Track rejected endpoint trials separately from refinement
ambiguities and log the smallest accepted pivot. Preserve failures and
check for monotonic counts. A release would also need versioned trace
provenance, invalid-input defenses, accuracy across holdout-independent
topologies and degree ranges, and paired end-to-end resource tests.
A rigorous certificate would require verified arithmetic or independent
bounds on the signs.

The [archived clock](../archived/README.md) failed the g3 short-wave
prediction. [Conditional g6](../continuation/README.md) short responses
were close at unity even though the spectral gap shifted. The [first
eight modes](../modes/README.md) shifted by different factors. A local
return can be insensitive to distant edits while global slow relaxation
changes. A faster scalar solver can test that gap efficiently. It cannot
establish a common transfer clock, geometric universality or a physical
propagation law.

## Replay

From this directory run `bash replay.sh` with C1 dependencies and g++
supporting C++17. The script caps resources, validates evidence, runs
regressions and recomputes the original and guarded checks. Reproduction
compares deterministic fields only. Cross-platform floating point and
long-double representation can change adjacent thresholds and guard
outcomes. Keep the archived evidence on mismatch.
