# NEXT-96 · A4 exploratory distance pilot

This feasibility follow-up uses the [A3 redesign](../A3/README.md) after the [prospective support check](../A3r2/RESULTS.md). The original REC05-slot failure remains in force. Separate from confirmation, blind validation and A3r2, this pilot uses eight fresh independent paired histories only. It stops at g5. Q must freeze this record and code before any draws. No holdout release or claim promotion.

## Design

Namespace 0x4e394134 (1312375092), h=1..8, roots 0 and 1, PCG64 SeedSequence([1312375092,h,s]). Streams 0–3 are REC05 parent slot, inheritance, innovation and sorted-neighbor rank, shared across roots and arms. Use original T/D asynchronous growth, q=.50 and ε=.25. Grow to g3 (216 edges). Before any gap calculation use the unchanged [matching algorithm](../A3/revision/redesign.py) and [A3r2 rule](../A3r2/PROTOCOL.md) including deterministic optimizer Random(5), 512 proposals, early stop only at zero, up to 32 further matchings per band, exact witness checks and 10 × span ≤ Z0. Record every root regardless of matching failure. No substitutes or relaxed thresholds. A complete comparison requires passing all 16 cases. If a valid candidate misses the cutoff, retain and label its measurements, report complete paired cases separately and mark the full comparison incomplete. If no witness is found, continue the control and other roots. Keep numerical failures explicit.

| Module | Arms per root at g3, g4, g5 | Birth coupling |
|---|---|---|
| Untreated | control | Original REC05 draws |
| Active | short, middle, far | Share the control branch events and rank among lexicographically sorted adjacent edges |
| Passive | short, middle, far | Replay the untreated birth on the same slot |
| Secondary | short, middle, far | Common quantile with the untreated birth |

Short means 2–4 untreated hops, middle 5–9 and far ≥10 on every insertion. Same twenty oriented slots within a root across all treated graphs. Preserve tag positions and degrees at g3. Check identical passive births, tags and degree sequences at all sizes. Active tags and degrees can diverge after g3. The secondary module uses REC02 stream 7. Let p be the control probability of D, r an independent uniform and p′ the alternate probability. The common uniform is rp for a D control birth or p+r(1−p) otherwise. Give the alternate arm a D iff this uniform is below p′. This holds the control path fixed. At g3 the three treated modules duplicate each other.

## Registered summaries

Compute the normalized random-walk gap λ₂ by sparse symmetric shift-invert with a deterministic start and a residual check (<1e−9 for each of the first four modes). Stop modal interpretation at a tie as specified by the frozen solver. Use stationary degree volumes before bridge deletion with S=Σuv, U=S/(2M²), Z=Σ(u+1)(v+1). Save counts, residuals, tag mismatch, identities and event logs.

| Priority | Comparisons | Responses |
|---|---|---|
| Main exploratory | g5 passive, far−short, middle−short, far−middle | log gap, U, Z |
| Secondary | All three differences at g3–g5, separately for active, passive, quantile | Same three measures |
| Coupling check | g5 quantile−active for each band | Tag mismatch versus control |
| Restricted support | g5 passive on histories with exact g3 Z equality in both roots | Same main table |

Average the two root contrasts within each history before estimating means. Show root means separately. Exponentiate gap contrasts to ratios. A monotone faster-relaxation pattern predicts both adjacent ratios above one. Report opposing signs and ties. No threshold selection, causal mediation or universal law is tested. For the nine main contrasts report marginal 95% percentile bootstrap intervals and a joint 95% interval based on the 95th percentile of the maximum absolute standardized centered bootstrap deviation (zero variance coordinates stay fixed). Use 20,000 common paired history index draws from stream [1312375092,0,8]. Give exact two-sided sign-flip p values under symmetry and Holm adjustment over those nine with absolute tie tolerance 1e−14. These are exploratory summaries with only eight histories. Do not treat significance or lack thereof as confirmation or equivalence. If incomplete, withhold interval and p summaries. Give all unadjusted descriptive contrasts and exact-Z restricted sample counts, without interval claims on the selected subset.

## Reproduce from MG5

~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
dir=runs/NEXT-96/hour1/A/A4
sha256sum -c "$dir/FREEZE.sha256"
python "$dir/pilot4.py"
~~~
