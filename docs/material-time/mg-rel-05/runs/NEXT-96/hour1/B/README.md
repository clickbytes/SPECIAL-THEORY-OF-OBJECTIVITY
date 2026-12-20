# NEXT-96 B · conditional memory validation

This is a test of forecasts for two cut statistics from a fixed set of archived g3 graphs. It does not resample interventions or generate new initial histories. No eigengap or physical interpretation is tested.

## Evidence sequence

1. [B1](B1/law-check.json) recomputes 128 g3 graph summaries by literal edge deletion from [REC05](../../../../recovery05/PROTOCOL.md). It checks 554 ordered one-event transitions and replays seven composition bounds with decimal arithmetic. [B1 receipt](B1/receipt.json).
2. [B2](B2/targets.json) iterates the bridge count and weighted product recurrence from each g3 pair independently of the published product formula. Its pooled forecasts agree with [the original table](../../../../deduction/transport/laws.json). [B2 receipt](B2/receipt.json).
3. [Q2](../Q/Q2/memory-release.json) froze the scope and targets in commit `3f099e22ba68f9075db92bdf003907f29f1b44f1`. The [disposable pilot](B3/pilot.json) uses its own namespace. Eight complete repetitions supplied only conditional variance for planning. No pilot trajectory contributes to the final score.

The direction is always far minus local, also called long minus short. B counts bridges. For each bridge, u and v are its two side volumes, using vertex degrees **before** removal. S sums uv over bridges and U = S/(2M²) counts the mean number of unavoidable bridges between independent degree-weighted vertices. Z = S + (2M+1)B. For passive paired continuations, the mean differences after one more event are

    ΔB' = (1 + 1/M) ΔB
    ΔS' = (1 + 11/M) ΔS + 10 ΔB.

Only the initial pair is fixed. The next parent is uniform over current edge positions. The T stem contributes the same source term in both arms. Common future birth choices depend on the untreated control, and conditioning on those future choices would change the forecast.

## Exact compressed measurement

The [native implementation](B3/tree.cpp) evolves untreated incidence and tags forward, including sorted neighbor selection and the same swap-pop ordering as REC05. Each arm uses the same slot and birth arrays by construction. The two passive graphs can be measured without storing either expanded graph.

Each final edge starts with added degree volume w = 0 and exactly one cut between its terminals. If a slot is expanded, record the offsets x of terminal cuts, measured in added volume from the first terminal. Store just four integers per slot, the total added volume w, cut count b, sum s of offsets and sum q of squared offsets. With left external degree volume u and final total V = 2M, its cut products sum to

    Σ (u+x)(V−u−x) = b u(V−u) + (V−2u)s − q.

Undo replacements from the final slot array. Each parent has w equal to ten plus the six child volumes. Only its first and last **terminal leads** separate terminals. These are indices 0 and 1 for T, 0 and 5 for D. Keep the first lead's offsets and shift the second lead's offsets by w minus its own added volume. For shift d, s increases by db and q by 2ds + d²b using the pre-shift moments. Restore the displaced last slot after reading all child summaries.

Every T introduces a pendant stem. Its initial triangle side has degree volume seven, augmented by all substitutions in its three triangle edges. The remaining terminal cuts of the stem are counted with that right external volume. They persist regardless of whether the replaced edge was a bridge. Nested stems are counted once at their own birth. No cut inside a triangle or diamond separates its terminals except the two leads. The other contributions come from the original g3 bridges. For each, the left external volume adds w from each originally internal edge on that side. A literal g3 deletion determines those edge sets. This yields absolute B and S for both arms. Signed 64-bit arithmetic suffices since all products and squared offsets are bounded in aggregate by M(2M)² at these sizes.

[Archived checks](B3/benchmark.py) compare 384 g3–g5 levels of both passive graphs and every archived slot and birth array against untreated regeneration. [Independent validation](B3/independent.py) grows both full graphs forward and uses a separate iterative sparse low-link traversal. It also recomputes untreated births using edge tuples instead of mutable slot indices. Histories 12 and 20, both roots, first and last repetition were fixed for the direct checks. [Small tests](B3/test_tree.py) exercise every motif word of length four on four adverse slot sequences including repeated replacement of the last slot.

## Conditional uncertainty and replay

The sealed design uses 128 independent repetitions over all 32 archived histories. Each repetition is a single draw of the 12-dimensional vector, preserving both roots, arms and generations. Within each history, slots, inheritance, innovation and neighbor uniforms are shared between roots. Birth choices are shared within each root across both passive arms. The CSV records separate B and S for short and long and hashes of each complete common slot and birth stream through g7. All g6/g7 rows must be present.

The Student intervals and 20,000 whole-repeat bootstrap resamples measure conditional Monte Carlo error. Their family has 12 cells. The separate paired resampling of 32 original histories in B2 describes how the forecast itself varies with the archived sample. It cannot be reduced by increasing the number of continuations. The design power is an approximation based on pilot covariance and Gaussian errors. The precommitted 5% band concerns numerical resolution only.

Use the Linux MG5 environment with NumPy, SciPy, pytest and g++. From this directory use

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python B1/check.py
python B3/benchmark.py
python B2/seal.py
python -m pytest -q B3/test_tree.py
python B3/run.py
```

The runner validates the release and sealed inputs. Each completed repetition is saved atomically before consolidation. The same command resumes an interrupted computation. A complete CSV triggers scoring only. For a full independent replay, work on a separate clean copy, move the generated B3 CSV, statistics, main resources and receipt out of that copy, and run the same command with the original approval files and release. Compare the CSV and statistics hashes to the original evidence. Timing and memory readings may differ. The archived results remain untouched.

## B3 outcome

[All 16,384 rows](B3/continuations.csv) and [12 conditional contrasts](B3/statistics.json) passed the frozen numerical resolution criterion. The largest relative point error was 0.686%. Even the most distant endpoint of a simultaneous interval was within 2.472% of its target. The minimum raw p was 0.263 and all Holm values were 1. The precommitted 5% test uses interval containment. The zero-error tests alone could not establish this precision.

| Pooled contrast | Target | Estimate | Simultaneous conditional interval |
|---|---:|---:|---:|
| ΔB/M at g6 | −0.000640010 | −0.000642337 | [−0.000648561, −0.000636113] |
| ΔB/M at g7 | −0.000152640 | −0.000153072 | [−0.000154598, −0.000151546] |
| ΔU at g6 | −7.664842 | −7.644708 | [−7.716781, −7.572636] |
| ΔU at g7 | −10.967622 | −10.930850 | [−11.038736, −10.822964] |

A decreasing difference in the fraction of bridges coexists with an increasing absolute mean difference in unavoidable bridge counts. A few edges can separate large volumes. The [receipt](B3/receipt.json) covers all 128 repetitions and the 32 independent direct graph checks. [Resource measurements](B3/resources-main.json) include Linux process high-water marks and elapsed time. The complete validation command below independently recalculates the product forecasts, scalar means, standard errors, intervals and Holm values in addition to the deterministic graph checks. All eight tests passed.

```bash
python -m pytest -q B3/test_tree.py B3/test_evidence.py
```

## Related checks after B3

- [Signed count variance](variance/README.md) explains why agreement in expectation can coexist with persistent relative randomness.
- [A3 peer review](a3-review/README.md) gives explicit obstructions to the original fixed-slot design and verifies the redesigned witnesses.
- [g8 planning](g8-plan/README.md) and [g8 conditional validation](g8/README.md) cover the direct continuation. The optional time extension was unused.
- [g9 conventional benchmark](g9-plan/README.md) estimates cost for shared-root slot streams. The [independent-root genealogy proof and validation](canonical/README.md) establish a separate, faster route to signed marginal contrasts only.
- [Expected traversal size and g10–g12 predictions](complexity/README.md) extend the conditional formulas without further simulation.

## Archive integrity

Run `sha256sum -c SHA256SUMS` from B to check this complete evidence bundle. Each receipt's source commit denotes the initial Q0 intake. Later approval commits and input manifests identify the corresponding releases. The combined local validation command is `python -m pytest -q B3 variance canonical g8 complexity`. It performs 17 checks without any new simulation.
