# G-cost — when reusable spectral intervals save calculation

**MG5-G-DEV-20261220-06. Fixed resource benchmark and numerical interval abstention rule.** On 18 g6 edited graphs from six shared untouched prefixes, the reusable harmonic/quadratic interval path took 9.96 seconds, versus 20.66 seconds for independent four-solve numerical gap references and guarded dynamic endpoint counts. The single ordinary shift took only 4.31 seconds. At g5 the new interval method was slower than both baseline calculations. This establishes a limited reuse advantage under the measured workload, not equivalent accuracy or a production solver replacement.

The [frozen protocol](PROTOCOL.md) was finalized in ffeff70f4d (initial design ea42c92fe6) before timing. It uses only fresh histories 1, 8 and 16, both roots, all matched edits and their previously committed g5/g6 graph hashes. The g6 module estimate uses the actual later untouched g6 control, so this is a same-size numerical benchmark and does not create another g6 forecast from g5. All 36 graph endpoints pass hash checks, independent exact-reference agreement, and numerical interval admission.

## Matched timing results

All times in seconds, measured within one process under existing production contention, one BLAS thread, 3 GiB VM cap and nice priority 10. The common control growth is shared by all methods and shown separately.

| Method | g5, 6 roots × 3 edits | g6, 6 roots × 3 edits |
|---|---:|---:|
| Shared control growth | .077 | .594 |
| Reusable module and pole setup | 1.161 | 6.906 |
| Coarse harmonic + quadratic + bracket checks, per arm | .164 | .170 |
| Coarse total, including setup | 4.111 | 9.964 |
| Single ordinary shift + graph generation, per arm | .033 | .239 |
| Single-shift total | .597 | 4.308 |
| Four independent solves + v3 endpoint checks + graph generation, per arm | .138 | 1.148 |
| Full numerical reference total | 2.492 | 20.660 |

At g6 the interval path is about 2.07 times faster than the full numerical reference in this sample. Its estimated break-even under average observed costs is 1.18 edited arms per shared root setup (therefore two or more arms in integer terms). A single shift remains faster for three edits and is not the independent index acceptance test. At g5 even the per-arm interval cost exceeds the full reference cost. The interval path should therefore be considered for screening many g6 interventions, with independent reference fallback, only after separate accuracy and release decisions.

The g5/g6 coarse per-arm harmonic computation is approximately .004s, quadratic bisection .067s, and analytic bracket search plus dynamic checks approximately .092–.100s. The repeated reduced-matrix evaluation and Python module assembly dominate, suggesting where a compiled implementation might help. No unmeasured speed improvement is claimed. The exact numerical reference validates agreement at 1e-7 and endpoint inertia at measured gap×(1±1e-4), whereas the coarse interval may be much wider. The timing methods do not provide equivalent precision. Peak process RSS was 194,184 KiB; the full run including the fresh endpoint abstention audit took 45.3 seconds.

All individual durations, admission states, hashes, intervals, estimates and full reference values are retained in [benchmark.json](benchmark.json). A repeat's hardware timing can differ.

## Interval-based abstention

For a numerically admitted same-size bracket [L,U] containing a positive gap, take the geometric midpoint m=sqrt(LU). Its worst multiplicative factor is at most sqrt(U/L). A 5% multiplicative tolerance therefore requires U/L≤1.05²=1.1025. For two arm gaps use the ratio interval

\[
\left[\frac{L_{\mathrm{high}}}{U_{\mathrm{low}}},\frac{U_{\mathrm{high}}}{L_{\mathrm{low}}}\right].
\]

Its relative factor is sqrt((U_high/L_high)(U_low/L_low)). The ratio tolerance uses the corresponding product ≤1.1025, and a sign is resolved only if the interval excludes one. If either bracket lacks admission or the product exceeds the threshold, abstain from the quantitative claim and use an independent full reference when the requested precision warrants it. A harmonic fallback is separately identified; validity of its interval does not establish a reliable quadratic root.

This mathematical rule is motivated by the existing 5% reporting precision and is fixed before counting coverage. For the fresh g5 brackets we now additionally checked both predicted endpoints with guarded dynamic v3. All 96 pass (lower count one, upper at least two), as well as being covered by the independent measured gap.

| Development set, same-size rootwise calculations | Gap estimates satisfying 5% factor | Ratios satisfying 5% factor | Definite ratio sign |
|---|---:|---:|---:|
| G-pole archive g5 | 803/832 | 724/800 | 765/800 |
| G-fresh g5 | 94/96 | 88/96 | 93/96 |
| Fixed benchmark g5 | 18/18 | 17/18 | 16/18 |
| Fixed benchmark g6 | 18/18 | 16/18 | 17/18 |

The guarantee is conditional on valid enclosing intervals. The analytic inequalities and independent numerical endpoint checks are documented in [G-pole](../next-decision-G-pole/README.md), where exact integer pole bounds are separated from floating gap intervals. The 5% factor bounds the gap or ratio at its bracketed size; it does not bound extrapolation from g5 to g6 or establish reversal sensitivity. A sign interval may be resolved even when its width does not satisfy the quantitative tolerance.

The resource comparison and abstention coverage leave the fresh chronological forecast unchanged. Reproduce with `bash replay.sh` from this folder. Source and evidence manifests are checked, then the benchmark is rerun in a temporary sibling folder. The verifier checks graph identities, numerical intervals, reference values and fixed rule counts, while retaining machine-dependent timing as a new measurement. No fresh stream or production release follows.
