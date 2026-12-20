# E4 complete pilot — geometry benefit reverses under strong innovation

**MG5-E4-DEV-20261220-02. Audited full family50 pilot evidence.** The 125-cell, g3–g6 grid reproduces the exact joint identity count law. Local sequencing strongly changes bridge-trap geometry even at matched cumulative D counts, but the sign of that change reverses in the high-innovation/low-inheritance region. A simple universal assertion that local ordering always reduces small bridge traps is contradicted descriptively on this finite pilot grid. Independent targeted confirmation is required because the strongest positive and negative cells were selected from these outcomes.

The full-grid readout was frozen at 9881c7ebec following coordinator authorization. Native archive commit 4840b5f60063bc17fd8957a5b13fd23f6beafed9, closed receipt pilot-1797806814149798629.json SHA256 f1a09bedf883f5f1a236264628e32cdb3305d1b2acf191c32ba49f59516848d0, all 8,000 E4 growth tasks and 9,296 total audited with zero errors. The reader verifies each state identity/runtime hash and growth/base/10 artifact size and SHA256. All 32,000 level rows are retained in [compressed raw evidence](full-readout/rows.csv.gz), including each state and artifact hash, exact active and cumulative D counts and F64. The matched candidate/shuffle cumulative counts agree at every checkpoint. No 51/52 data was opened.

## Exact fixed-root null

Every one of 8,000 identity root-level count and cumulative birth observations reproduces exactly from an independent slot-bitset replay of the native family50 PCG streams. Opposite roots remain complements. The complete grid statistic is 3.97895 and its [joint calibrated rank](README.md) p is .83651. This supports implementation fidelity and does not imply equality of another kernel or geometry. Raw fixed-root variance, pooled-root second moment, paired-average variance and each root's Binder are distinct fields in [moments-readout.csv](full-readout/moments-readout.csv). At g6 the observed fixed-root variance maximum for all four kernels occurs at the off-grid historical pair q=.75 ε=.10 (f=.025), with identity sample .24724 versus analytic variance .08223. In the native common-stream sample, this variation is shared between kernels. The exact global null test does not reject the fixed-root identity law. Neither a sample variance maximum nor its apparent shift identifies geometric criticality.

A candidate root D-share gap comparison over 125 cells at g6 has mean deviation −.00116 from the paired identity control. One cell has an exploratory max-band entirely negative and none entirely positive. The no-fit analytic finite root-memory product predicts g6 mean root gaps within approximately .05 RMSE for all four branches. A training-only sensitivity factor α=.95 chosen from the predeclared grid does not improve the point held-out error.

| Kernel | Exact null held-out g6 RMSE | Training α=.95 RMSE | g5 carry-forward RMSE |
|---|---:|---:|---:|
| Candidate | .05114 | .05223 | .04025 |
| Balanced | .05147 | .05254 | .04022 |
| Identity | .04890 | .04967 | .04034 |
| Shuffle | .05154 | .05256 | .03977 |

All paired training-refit interval comparisons against the exact null span zero. The pilot has only three preceding sizes, not the registered independent g7/g8 holdout. This is a finite-range descriptive memory comparison, not a phase-transition decision. The exact topology-free variance crossover at f=5/24 already provides a separate non-geometric explanation for apparent Binder or variance changes. [Native conditional drift clarification](DRIFT-INTERPRETATION.md) preserves shuffle's undefined conditional fields.

## Geometry sign reversal

F64 benefit means F64(shuffle)−F64(candidate) after the same 10% degree-preserving disturbance rule; positive means fewer small bridge-trap vertices in candidate. At g6 the 125-cell mean is +.05310. Seventy-nine cells have exploratory max-standardized bands entirely positive and nineteen entirely negative, with the remaining cells unresolved or exactly zero. The strongest observed positive is +.14585 at q=.30 ε=.10, while at q=0 ε=1 the effect is −.06650. All eight paired histories agree in sign at these two selected endpoints and at the fixed reference q=.50 ε=.25.

| q | ε | g3 | g4 | g5 | g6 | g6 positive blocks |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | −.03197 | −.04739 | −.06218 | −.06650 | 0/8 |
| .30 | .10 | .05532 | .10073 | .13254 | .14585 | 8/8 |
| .50 | .25 | .05639 | .08743 | .11397 | .12619 | 8/8 |

At g6 q=0 ε=1 the T/D-root means are −.06423 and −.06876. The corresponding means for q=.30 ε=.10 are +.14331 and +.14839. Exploratory max-band intervals for the root-paired means are [−.0716,−.0614] and [.1320,.1597]. These are **descriptive** whole-history bootstrap bands from 10,000 shared draws; the earlier urn calibration demonstrates potential undercover at n8, so they cannot supply confirmatory error control. The sign reversal is the targeted independent pilot's question, with q=.50 ε=.25 as fixed reference.

![Complete regular E4 g6 map](full-readout/phase-map.png)

The negative region includes low q and ε≥.6. At q=0 ε=1 candidate is identical to identity (always flip the parent), creating deterministic tag parity along edge genealogy. The matched shuffle preserves cumulative birth counts per block while breaking that sequence. This is a candidate explanation, not a proof of a bridge-trap mechanism. At f=.5, identity birth exchangeability is a separate exact null; age-matched controls and independent targeted histories are assigned separately.

## Frozen refinement result and next step

The original E4-R01 rank rule on 121 regular cells and 220 adjacent edges chooses (q,ε)=(0,0)→(0,.1) and (.1,0)→(.1,.1), yielding 21 combined protocol points. It was executed unchanged. Its median absolute root-magnetization-gap changes are 2.0743 and 1.9365, while the corresponding absolute F64 benefit changes are .13686 and .13627. Thus the fixed rank is dominated by the trivial memory-loss boundary as well as a geometry change. Do not replace these points with the sign-reversal cells; the independent sign study has its own protocol and seed namespace. Full ranked scores and coordinates are preserved in [readout.json](full-readout/readout.json).

The independent sign-target study uses 32 fresh paired histories at q=0 ε=1, q=.30 ε=.10, and q=.50 ε=.25, with g6 first and a fixed first-eight chronological g7 subset. Memory agent independently studies identity exchangeability and genealogy/age controls. E5 A/B geometry transfer remains a separate inquiry; no C or 51/52 release follows.

## Reproduction

The authenticated readout completed in 1m17.8s under one BLAS thread, 3 GiB VM and nice priority 10. Run `bash replay-readout.sh /path/to/verified/native/mg-rel-05` against the immutable archived native data and receipt. It verifies all source hashes, independently reconstructs identity counts, repeats the unchanged native refinement, regenerates and compares the four tabular outputs and renders the figure. Archive [evidence manifest](FULL-READOUT.sha256) covers raw compressed and derived artifacts. The uncompressed table's SHA256 is preserved separately. Figure bytes depend on plotting environment; the underlying tables are fixed. No promotion of H5, H4, or U2–U4 is made.
