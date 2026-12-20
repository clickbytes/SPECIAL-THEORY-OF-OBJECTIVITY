# Which bridges matter for transport?

Long rewirings reduced the average number of unavoidable bridges by nearly half in matched passive replay, yet one graph had a smaller spectral gap with long links at all three sizes.

![Bridge contrasts by size and individual paired outcomes](bridge-effects.png)

## Design and units

The [secondary analysis](DESIGN.md) at 292def44 uses **existing observations** from [REC04](../../recovery04/PROTOCOL.md) and [REC05](../../recovery05/PROTOCOL.md). Primary results were already known. There are 32 independent histories per design with both roots, g3–g5 and all arms linked. No new sample or formal promotion. The long and short arms use initial distances ≥10 versus 2–4 hops. REC05 preserves the original 20 slots and endpoint roles. Passive growth uses the same untreated future birth choices and parent slots. Active feedback is analyzed [separately](../feedback/README.md).

U counts bridges separating two independently drawn vertices, each sampled in proportion to degree. We integrate over **all** such pairs by summing cut weights, without random probes. B/M counts bridges equally and F64 counts vertices in small regions behind bridges at the fixed 64-vertex cutoff. The normalized gap sets the rate of the slowest nonconstant mode for unit-rate random-walk diffusion. Its reciprocal is the mode's relaxation time. These measures answer different questions.

## Paired results

Long minus short unless given as a ratio. Estimates are g5 passive. Each interval is a nominal 99% paired bootstrap interval. Each p column shows raw / Holm-adjusted sign-flip p within that design's five contrasts. Fractions below are in percentage points (pp).

| Quantity | REC04 estimate [interval] | p | REC05 estimate [interval] | p |
|---|---:|---:|---:|---:|
| Gap ratio | 3.843 [3.331, 4.436] | .00001 / .00005 | 3.053 [2.610, 3.615] | .00001 / .00005 |
| B/M (pp) | −.399 [−.436, −.363] | .00001 / .00005 | −.277 [−.322, −.236] | .00001 / .00005 |
| F64 (pp) | −.319 [−.470, −.158] | .00004 / .00005 | −.0889 [−.1911, +.00026] | .01811 / .03622 |
| U | −6.171 [−6.921, −5.440] | .00001 / .00005 | −5.725 [−6.867, −4.745] | .00001 / .00005 |
| Gap ratio g5 / g3 | .762 [.699, .836] | .00001 / .00005 | .941 [.828, 1.051] | .20777 / .20777 |

[Machine-readable results](bridges.json) include both root summaries and signs. Log ratios and additive differences are first averaged over roots within each history. Intervals use 20,000 shared history draws, with Bonferroni target coverage 95% per design. Two-sided sign flips assume symmetry and use 100,000 sign vectors with plus-one correction. The smallest displayed p is rounded from 1/100001. Intervals are approximate. The REC05 F64 interval crosses zero despite its adjusted p. Leave that endpoint unresolved under the dual criterion. In 26/64 root pairs F64 was identical. Attenuation of the gap ratio is visible in REC04 and unresolved in REC05. Neither supports a common decay law.

In REC05 at g5, mean B/M was 12.553% for short and 12.276% for long. U fell from 11.796 to 6.072 (48.5%). The mean largest smaller-side degree fraction across bridges fell from 35.15% to 10.63%. The active comparison gave 11.813 versus 6.078. The effect is consistent with bypasses around large regions. This observational contrast does not isolate a mediator. A rewire also changes paths through regions with multiple exits.

## An exception with an exact sign

Both designs had positive root-averaged g5 gap contrasts and negative U contrasts in all 32 histories. Averaging over roots hides two exceptions in REC05. The D root of history 12 had fewer unavoidable bridges **and a smaller gap** with long links. The T root in that same history gave an active ratio of about 4.70, masking the reversal. The D root of history 20 had more unavoidable bridges and a larger gap. These are individual counterexamples to deterministic sign rules. They were selected retrospectively and do not estimate the population frequency of reversals.

| History 12, D root | Short active gap | Long active gap | Short passive gap | Long passive gap | Exact separating threshold |
|---|---:|---:|---:|---:|---:|
| g3 | .00306578 | .00283192 | .00306578 | .00283192 | 3/1,000 |
| g4 | .000341639 | .000341319 | .000344234 | .000341255 | 3,414/10,000,000 |
| g5 | .0000392295 | .0000349536 | .0000395151 | .0000349511 | 37/1,000,000 |

At g5 the active gap is 10.90% lower. In passive replay F64 is identical, the largest bridge mass is identical and U falls by .819. The passive gap still falls by 11.55%. The ratios compare long with short, not with untreated growth.

[Exact certificate](certificate.json) · [Elimination code](certificate.py) · [Independent numerical review](../../review05/REVIEW.md). For a threshold p/q, use the integer matrix q(D−A)−pD. Its number of negative directions equals the number of normalized eigenvalues below p/q by diagonal congruence. Eliminate a vertex by completing the square with its rational pivot. Add one negative direction for a negative pivot and recurse on the Schur complement. All pivots are nonzero. The count equals one for short, two for long, in all six comparisons. Connectedness supplies the common zero eigenvalue. This certifies the strict inequalities without relying on rounded eigenvalues or a floating-point tolerance. Thresholds were chosen after inspection to check ordering only.

## An exact conditional forecast

The [paired recurrence](PROOFS.md) uses only the g3 cuts. It predicts ensemble mean differences over random continuations of these initial graph pairs with uniform shared slots and shared births. No fitted coefficient or spectral data enter. The formula was derived after viewing g3–g5. Agreement at observed sizes is retrospective. The g6 and g7 rows are unmeasured analytic targets, conditional on g3, not forecasts conditional on the realized g5 state. Experimental validation would require new continuations.

| REC05 size | Predicted B/M difference (pp) | Observed (pp) | Predicted ΔU | Observed ΔU |
|---|---:|---:|---:|---:|
| g3 input | −4.709 | −4.709 | −2.649 | −2.649 |
| g4 | −1.125 | −1.163 | −3.751 | −3.944 |
| g5 | −.268 | −.277 | −5.358 | −5.725 |
| g6 | −.0640 | Pending | −7.665 | Pending |
| g7 | −.0153 | Pending | −10.968 | Pending |

All 64 root pairs in each design had negative initial ΔZ. The [full calculations](laws.json) include REC04. This concerns an absolute difference in U. It does not imply a growing relative gap benefit. A second [exact bound](PROOFS.md) shows that in REC05 passive growth the two mean heat return curves differ by at most 10/N in absolute probability at every time. Only 20 edges differ at g5, or 0.257% of edges, despite a 3.053 geometric mean gap ratio. That fixed number comes from the special coupling and the two-terminal geometry.

## Traceability

* REC04 [levels](rec04-levels.csv) and [contrasts](rec04-contrasts.csv).
* REC05 [levels](rec05-levels.csv) and [contrasts](rec05-contrasts.csv).
* [Analysis code](bridges.py), [law checks](laws.py), [figure](figure.py), [tests](test_transport.py), [replay](../reproduce.sh).

Each level file has 768 rows covering active and passive short and long arms. The control participates in replay checks. Empty change-support fields for active arms are outside the common-birth calculation. The published bridge counts matched the independent subtree boundary calculation for every analyzed graph.
