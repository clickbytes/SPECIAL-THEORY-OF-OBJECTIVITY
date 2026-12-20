# The ordinary F64 ordering benefit survives in the identity rule and after age control

**Evidence status: SUPPORTED_IN_TESTED_RANGE for the registered g6 mechanism family.** All 32 independent validation histories completed both roots, all three rules and their own exact and age-stratified shuffles. The 12 simultaneous difference-of-benefits intervals are inside the fixed ±.02 margin, and all four identity ordering benefits are positive. This supports a shared ordering benefit in the ordinary q=.50, ε=.25 rule class. It does not show that neighborhood copying has no effect on all graph observables, topology-targeted edits or other parameters.

The [prospective protocol](PROTOCOL.md) was frozen at e89137505a. The [pilot](PILOT.md) and variance-only sizing selected n=32. The independent [allocation freeze](VALIDATION.md) at cfc6f1ad9f fixed all 32 chronological histories, g6 primary, first8 g5 rank16 and first8 nested g7 secondary extension. Fresh family 0x4d334192, outside main families 50/51/52. No old history was used as fresh validation.

## Existing evidence and new scope

The completed [E1 pilot](../next-decision-Q-e1/README.md) provides only candidate's own exact shuffle. The [E3 complete readout](../../e2-e3-readout/COMPLETE-PILOT-656-REVIEW.md) contains plus/minus/zero with both shuffle variants. It verified all 240 frozen drift invariants; all 20 evolving H3 primary intervals crossed zero. Ordinary shuffle's integrated interface mass was higher by .05845–.06079 at g7, but Holm p=.46875. These are complementary metrics/rules. [Task overlap](overlap.json) proves the current per-rule matched controls were not duplicated.

Each source's shuffle preserves its exact birth D counts in each chronological growth block. Age shuffle independently preserves those counts within log2 parent-edge age bins. Common physical parent stream, branch uniforms and aligned diagnostic random words pair all arms. The native 2%→10% degree-preserving disturbance is applied only at measurement. F64 counts vertices in the union of smaller sides of bridges of size≤64, divided by total vertices.

## Primary g6 result

Benefit = disturbed F64(matched shuffle)−F64(ordered source), so a positive value represents fewer small trap-side vertices in the source. 32/32 complete histories (exact pointwise 95% feasibility [0.89112,1]). Both roots retain their own primary cells.

| Rule | Exact T | Exact D | Age T | Age D |
|---|---:|---:|---:|---:|
| Candidate | .118855 | .131797 | .117285 | .133790 |
| Balanced | .119522 | .132221 | .117817 | .134548 |
| Identity | .119998 | .132819 | .118054 | .134982 |

These are absolute fractions, approximately 11.7–13.5 percentage points. The registered primary family contains 12 pair/root/shuffle differences of benefit and four identity benefits, with two-sided Bonferroni Student intervals (5% joint family error).

| Difference of benefits | Exact T [simultaneous interval] | Exact D | Age T | Age D |
|---|---|---|---|---|
| Candidate−identity | −.001143 [−.005704,.003418] | −.001021 [−.004082,.002039] | −.000769 [−.005975,.004436] | −.001192 [−.005144,.002760] |
| Balanced−identity | −.000476 [−.005309,.004358] | −.000598 [−.003472,.002277] | −.000238 [−.005520,.005045] | −.000435 [−.003677,.002808] |
| Candidate−balanced | −.000667 [−.001542,.000208] | −.000424 [−.001529,.000682] | −.000532 [−.001147,.000084] | −.000758 [−.002396,.000881] |

All 12 intervals sit inside ±.02. Descriptive sensitivity: all also inside ±.01; seven inside ±.005 and five unresolved. No margin was modified after observing results.

| Identity benefit | Mean | Simultaneous interval |
|---|---:|---|
| Exact T | .119998 | [.112484,.127512] |
| Exact D | .132819 | [.126973,.138664] |
| Age T | .118054 | [.109591,.126518] |
| Age D | .134982 | [.128839,.141125] |

All four lower bounds exceed zero. Thus explicit neighbor copying is unnecessary to generate the observed large F64 difference at this parameter and size. Symmetric noisy inheritance and event ordering are a simpler explanation consistent with the data. The experiment controls exact cumulative births and parent age strata, but ordinary shuffles need not preserve active composition or parent→birth transitions. A stronger genealogy-conditioned control is the next mechanism test.

Rank-16 trap-share secondary at disturbed g5 on the predeclared first eight validation histories also has positive mean benefit in all 12 rule/root/shuffle cells (.09496–.11579). The identity means .10023–.11579 remain positive. No separately powered rank-16 equivalence criterion follows.

## Limits

This is an independently validated finite g6 mechanism result outside the campaign's registered 51/52 releases. It neither satisfies full G1 nor promotes U1–U4. The F64 observable is not a spectral dimension or physical time. The [active topology-targeted boundary challenge](../next-decision-M-active-boundary/README.md) established a separate source-equivalence failure under deliberate high/low N12 intervention. That boundary remains intact. Equality of ordinary aggregate F64 benefits within a fixed tolerance and targeted changes in other conditional source observables can coexist.

[Complete validation primary and secondary readout](validation-summary.json). [All histories and raw sequences](validation). The nested g7 and rank6 supplement have separate predeclared readouts and must not be added as independent histories.

## Verification

Frozen source replay uses native oriented TD insertion, branch draw order, exact/age matched permutation and perturbation. Independent graph-mask and rank checks compare a separate negative-shift eigensolver on selected histories. The audit checked 576 sequences, 8,154 exact/age-stratum records, all 144 native rank16 rows COMPUTED, and all 18 independently re-solved g5 rank16 rows on validation history1. Histories1 and32 passed independent native F64 replay. Raw arrays retain common slot ids, parent ages and all source/shuffled event sequences. Atomic records bind code and raw hashes. [Validation audit](validation-audit.json).

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c VALIDATION.sha256
nice -n 10 python analysis.py --family 0x4d334192 --folder validation --output /tmp/mgrel-m-shuffle-validation-summary.json
cmp validation-summary.json /tmp/mgrel-m-shuffle-validation-summary.json
nice -n 10 python audit.py --family 0x4d334192 --folder validation
sha256sum -c VALIDATION-EVIDENCE.sha256
```

All failed or unverified rows, if any, remain explicit. No changes were made to production workers, frozen campaign ledgers or families51/52.
