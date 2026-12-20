# Passive memory predictions transfer to new starts with one unresolved cell

**Evidence status: exploratory, partial precision support.** In 32 previously unused paired g3 histories, the conditional signed far-minus-local memory laws remained close to their predicted values at g9. Five of six new-start simultaneous intervals fit inside the frozen 5% relative precision margin. The D-root bridge fraction remains unresolved. The separate archived-start spot checks at g10–12 support 14 of 18 cells. No cell's interval lies entirely beyond the tolerance.

The protocol was frozen at commit `96d265eb1e` before generating starts. [Protocol](PROTOCOL.md), [frozen manifest](FREEZE.sha256), [raw integer data](raw.csv), [starts and matched edits](starts.json), [complete simultaneous interval table](moments.json). Original law and sampler are documented in [canonical proof](../../runs/NEXT-96/hour1/B/canonical/PROOF.md) and [complexity forecasts](../../runs/NEXT-96/hour1/B/complexity/README.md).

## Pooled results

All values are signed differences, far minus local. U is the expected number of unavoidable bridges between two degree-weighted random vertices. B/M is the fraction of edges that are bridges. Values below multiply B/M by one million. Error intervals are Bonferroni Student intervals (24 cells, two-sided family error 5%).

| New or archived starts | Level | Quantity | Predicted | Observed | Simultaneous error interval | Decision |
|---|---:|---|---:|---:|---|---|
| New | 9 | B/M × 10⁶ | −7.9353 | −7.9916 | [−0.2499, 0.1372] | Inside |
| New | 9 | U | −21.2811 | −21.4386 | [−0.6718, 0.3568] | Inside |
| Archived | 10 | B/M × 10⁶ | −2.07065 | −2.07537 | [−0.05917, 0.04972] | Inside |
| Archived | 10 | U | −32.1365 | −32.0886 | [−0.8184, 0.9142] | Inside |
| Archived | 11 | B/M × 10⁶ | −0.493839 | −0.488406 | [−0.006502, 0.017367] | Inside |
| Archived | 11 | U | −45.9864 | −45.4323 | [−0.8708, 1.9789] | Inside |
| Archived | 12 | B/M × 10⁶ | −0.117778 | −0.117819 | [−0.003282, 0.003200] | Inside |
| Archived | 12 | U | −65.8051 | −66.0999 | [−2.1754, 1.5859] | Inside |

All 32 attempted g3 histories passed matched-edit feasibility in both roots (exact pointwise 95% binomial interval [0.8911, 1]). Each start's own bridge count and weighted-cut difference determined the conditional forecast before its continuation. At g9 the between-history standard deviation of predicted pooled U was 9.3324, compared with residual sample variation around the start-specific forecasts. This is a separate source of variation from repeated continuation sampling on a fixed archive.

### Unresolved results

| Level | Root and quantity | Error interval | 5% tolerance |
|---|---|---|---|
| g9 new | D, B/M × 10⁶ | [−0.28573, 0.37348] | ±0.32141 |
| g10 archived | D, B/M × 10⁶ | [−0.08678, 0.04211] | ±0.06520 |
| g10 archived | D, U | [−1.21715, 0.62902] | ±0.92749 |
| g11 archived | D, U | [−0.92344, 1.83274] | ±1.32721 |
| g12 archived | D, U | [−2.19125, 1.89100] | ±1.89920 |

An interval fully within both boundaries is classified inside, entirely beyond one boundary is outside, and otherwise unresolved. A point estimate alone gives no decision. The sample budget was fixed at 32 repeats with no claim of 90% power.

## Checks and limitations

The 8,192 signed integer rows comprise 32 histories × two roots × 32 repeats at four sizes. g9 uses new starts, g10–12 use original archived starts. The levels represent 10,077,696, 60,466,176, 362,797,056 and 2,176,782,336 terminal edges in the mathematically compressed sampler. At each level the first history's first and last repeat, both roots, agree against independent explicit terminal offset accumulation (16 checks). All 64 identical-state zero controls passed at g5. Three canonical exact tests passed. The new-history bootstrap takes whole paired history blocks, the archive inference takes whole repeat blocks, with 20,000 percentile replicates. The two roots' continuation streams and the four levels are sampled independently. The conditional forecast concerns signed marginal contrasts, with shared allocation within each root. It does not supply full graph trajectories, common physical root covariance, multitime covariance, absolute geometric observables, or active-growth dynamics.

G protocol peer review confirmed untreated input discipline and advised separate rootwise losses and numerical sign-tie sensitivity checks. G agent's reciprocal review confirmed model scope and the whole-block design.

Reproduce with one thread and 3 GiB VM cap from this directory:

```bash
sha256sum -c FREEZE.sha256
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
python audit.py
sha256sum -c EVIDENCE.sha256
```

The audit reconstructs all output in a temporary directory, comparing byte-for-byte, and checks raw integer identities. For new calculations only, `bash replay.sh` executes the frozen run and tiny tests.

The next decision is whether the conditional identity survives active growth. Derive which new pendant branches cease to cancel when the two arms receive different births; use a small explicit paired experiment with identical physical-slot draws and an independent active continuation protocol. Additional fixed-start simulation for the unresolved D cells requires prospective sizing.
