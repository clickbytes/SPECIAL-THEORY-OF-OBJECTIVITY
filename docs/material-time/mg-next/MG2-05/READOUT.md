# MG2-05 — conditional heat-bath criticality screen

**CONDITIONAL / OPEN.** 216 of 216 numerical cells have records, 0 are missing, 0 are intermediate, 23 satisfy all frozen chain convergence criteria and 193 remain unresolved after doubling. The conditional experiment tests matter statistics on supplied fixed D/T graph histories. G1/G2 have not established admissible geometry, so no geometry or physical criticality gate is promoted.

The [frozen protocol](PROTOCOL.md) and [conditional addendum](ADDENDUM-CONDITIONAL.md) require four independent chains per cell, four graph histories per family, 174/1038/6222 vertices, all nine beta values, lambda=1. The heat-bath algorithm samples the specified statistical model; its sweep counter has no physical time calibration.

All 1125 scalar conditional-probability checks passed, maximum absolute probability error 1.11e-16. The proper coloring test checks every edge before evolution. The same graph histories are supplied to every beta, with independently seeded chains. The first 100/200 warmup/measurement attempt and the allowed 200/400 repetition are retained separately.

## Chain convergence

| Family | N | .1 | .2 | .4 | .6 | .8 | 1 | 1.2 | 1.6 | 2 |
|---|---:|---|---|---|---|---|---|---|---|---|
| D | 174 | 3/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |
| D | 1038 | 4/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |
| D | 6222 | 4/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |
| T | 174 | 4/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |
| T | 1038 | 4/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |
| T | 6222 | 4/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |

Entries are passed/completed histories; 4 is the full denominator per cell.
Initial attempts passed 15; repeated attempts passed 8. Final or intermediate failures associated with R-hat: 192; ESS: 193. A cell can fail both.

## Convergence-qualified observables

The table reports mean Binder cumulants, susceptibility and xi/L_N over only the convergence-qualified histories. The full [descriptive screen summary](screen-summary.json) includes counts, ranges and means; the [data directory](data/) retains per-chain raw/connected correlations, moment numerators and denominators, effective samples, magnetization series and graph hashes. The correlation proxy is unavailable if its signed numerator/denominator conditions fail.

| Graph | N | beta | Histories | Binder s,t | Susceptibility s,t | xi/L_N s,t |
|---|---:|---:|---:|---|---|---|
| D | 174 | 0.1 | 3 | -0.004533 (3), -0.01696 (3) | 0.1368 (3), 0.3517 (3) | 0.1842 (3), 0.3443 (2) |
| D | 1038 | 0.1 | 4 | -0.01369 (4), -0.02688 (4) | 0.1341 (4), 0.357 (4) | 0.2979 (1), 0.3856 (4) |
| D | 6222 | 0.1 | 4 | 0.01406 (4), 0.005339 (4) | 0.1327 (4), 0.3195 (4) | 0.4589 (3), unavailable |
| T | 174 | 0.1 | 4 | -0.0004485 (4), 0.04634 (4) | 0.1383 (4), 0.3138 (4) | 0.2138 (2), 0.2005 (3) |
| T | 1038 | 0.1 | 4 | -0.02742 (4), 0.03304 (4) | 0.1327 (4), 0.3046 (4) | 0.231 (2), 0.28 (1) |
| T | 6222 | 0.1 | 4 | 0.01021 (4), -0.01064 (4) | 0.1326 (4), 0.3371 (4) | 0.3698 (2), 0.2556 (2) |

Each mean is followed by its number of available histories. These descriptive means are not pooled chain estimates and do not supply a physical correlation length.

## Decision

Convergence-qualified observables alone may be used for comparison across sizes and histories. When a temperature cell fails the fixed convergence screen, its observable values remain recorded as diagnostic evidence but do not establish equilibrium. A critical region requires mutually compatible Binder, susceptibility and correlation scaling across independently verified histories and sizes. The conditional screen does not establish a stable physical critical point.

## Reproduction

Commands from this directory:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py --budget 1200
python summarize_screen.py
python render_readout.py
```

The main numerical run is checkpointed per cell. [Result index](results.json) is written by the runner at normal exit or handled interruption. [Input hashes](execution-inputs.sha256) record the original data-generator and model implementations.

## Complete-screen disposition

All 216 cells were attempted, with 417 total chain-set attempts. The only converged temperature is beta=.1 (23/24 cells): the D history 33 at N=174 remains unresolved. Every one of the 192 cells at beta=.2 through 2.0 fails after its single permitted extension. Of the 23 qualified beta=.1 cells, the second-moment correlation proxy is unavailable in 10 s-sector and 11 t-sector cases. This grid offers no convergence-qualified multi-temperature critical-region determination. The result is **UNDERDETERMINED**, since nonconvergence does not rule out an actual critical region.

The run took 412.21 seconds. All 216 recorded cell hashes, 24 graph hashes and final stored source hashes were verified. The initial MG2-01 dependency hash is preserved by [execution-inputs.sha256](execution-inputs.sha256) and matches [the archived source revision](../MG2-01/reordered-run.py). Agent A confirmed that the shared MG2-01 runner changed during our run solely in execution ordering, large random-control eigensolver settings and solver labels. Imported graph construction and adjacency functions remained unchanged. The result index records the final on-disk dependency hash, whereas the execution-input hash identifies the initially loaded module. No chain was rerun for this provenance-only distinction.
