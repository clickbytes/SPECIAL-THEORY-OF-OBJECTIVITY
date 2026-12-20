# The passive contrast forecast holds at g9 under independent root sampling

All six signed mean forecasts passed the 5% simultaneous precision rule at 10,077,696 edges. The simulation samples only the terminal cuts needed to measure **differences**. It does not construct an untreated g9 trajectory or estimate the covariance from giving the two roots the same physical slot draws.

The [proof](PROOF.md) is the key restriction and simplification. Adaptive relabeling preserves conditional uniformity within a root. Both terminal leads can be followed under a common ordering. All new T stems cancel when subtracting the two passive arms. The allocation of substitutions to original edges has an exact joint Dirichlet–multinomial law. Given these counts, each slot's internal choices are conditionally independent of other slots. A recursive split into two ordered leads and the other four children is sufficient. Each arm uses the same allocation. The initial bridge sets and their cut sides still depend on the original intervention.

## Results

The [six-cell release](../../Q/Q2-g9-canonical/memory-release.json) at commit `189a5388` followed the [16-repeat pilot](PILOT.md) frozen at `120022e4`. Its independent [sizing calculation](sizing.json) selected 96 complete repeats with approximate family resolution 92.42%. The study used 32 archived g3 histories and both roots throughout. Within each repeat, the two roots use independent canonical genealogies. All means are long minus short. B/M differences are multiplied by one million in the table.

| Initial tag | Statistic | Predicted | Observed | Simultaneous conditional interval |
|---|---|---:|---:|---:|
| T | ΔB/M × 10⁶ | −11.8963 | −11.9051 | [−12.0897, −11.7205] |
| D | ΔB/M × 10⁶ | −5.4680 | −5.4331 | [−5.5637, −5.3026] |
| Pooled | ΔB/M × 10⁶ | −8.6822 | −8.6691 | [−8.7815, −8.5567] |
| T | ΔU | −31.9527 | −31.9829 | [−32.4333, −31.5325] |
| D | ΔU | −12.9631 | −12.7842 | [−13.1254, −12.4430] |
| Pooled | ΔU | −22.4579 | −22.3836 | [−22.6697, −22.0974] |

The largest point error was 1.380% relative to prediction. The largest relative interval endpoint deviation was 4.013% rounded upward. Both occurred for D-root U. Minimum two-sided raw p was 0.1610 and minimum Holm p was 0.9660. The [registered precision criterion](INFERENCE.md) uses interval containment. The [full scores](statistics.json) include 20,000 conditional whole-repeat bootstrap resamples and a distinct 20,000-resample paired-history analysis. For pooled U the latter interval was [−25.9585, −19.3450]. The narrower conditional interval in the table measures simulation uncertainty on the fixed archive. No new g3 histories were sampled.

The empirical SD of a complete repeat's mean bridge-fraction contrast, in millionths, was 0.6713 for T, 0.4747 for D and 0.4086 for the pooled mean. The [exact disagreement law](../variance/README.md) with independent roots gives 0.6312, 0.4273 and 0.3811 respectively. This is a descriptive check only.

## Scope of the computational saving

[Generation](resources-main.json) took 12.787 seconds for all 96 repeats, with 13.842 seconds including preparation and scoring. Peak RSS was 104,668 KiB. Independent replay is additional. The earlier [wide-integer estimate](../g9-plan/README.md) projected 657 minutes for a different 128-repeat design retaining untreated dynamics and shared root slot streams. The two budgets differ in outputs, coupling, replicate count and timing method. They do not measure a hardware speedup or a benchmark of identical jobs. The saving comes from integrating out unused branches. It does not apply to full graphs, eigenvalues, walks, active feedback or correlations across times.

## Verification

The [complete table](continuations.csv) contains 6,144 signed integer B and S pairs. The [run receipt](receipt.json) includes the eight registered in-run checks. The [post-run audit](audit.json) separately retraversed every genealogy with [explicit terminal offsets](validate9.py) and independently recomputed scalar estimates, standard errors, intervals and Holm values. All 6,144 signed pairs agreed. The audit shares g3 cut definitions and the same random inputs. It does not count as another independent experiment.

From B with one BLAS thread and the 3 GiB VM cap, run

```bash
(cd canonical && sha256sum -c PILOT.sha256 && sha256sum -c INPUTS.sha256 && sha256sum -c EVIDENCE.sha256)
python -m pytest -q canonical/test_genealogy.py
python canonical/pilot.py
python canonical/run9.py
python canonical/audit9.py
```

The runner validates the approved manifest and re-scores an existing table. The audit reconstructs every contrast from its existing seed. Tests include 11,424 explicit mixed paths, exact rational allocation probabilities and a two-event counterexample to shared-root equivalence.
