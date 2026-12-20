# E3/H3 result-blind readout specification

`e3_h3_readout_review.py` consumes only the checked `mgrel05.e2-e3-readout` v1 JSON structure. It does not open data, state, task ledgers, release manifests, schedulers or raw campaign artifacts. It admits family 50 E3 growth tasks only; other family/task metadata are excluded before their row records are inspected. Missing rows absent from the input bundle are reintroduced as explicit `MISSING` or `NOT_PLANNED` records.

## Fixed contrasts

The protocol defines a frozen-graph sign reversal at equal average proposal rate and asks for evolving K+, K− and K0 comparisons, with ordinary and log2 age-stratified shuffles separate. `hypotheses.csv` names sign reversal, integrated interface mass and a 0.01 active-fraction threshold, but it does not state the sign of the evolving active-share effect. The primary family therefore fixes the orientation `K+ − K−` and uses two-sided paired sign-flip p-values rather than assigning an unrecorded directional alternative. It contains active D-share and cumulative integrated positive-plus-negative interface exposure contrasts for every root and g3–g7 cell: 20 columns, all Holm-adjusted together.

Separate fixed Holm families report the K0 midpoint residual (`K0 − (K+ + K−)/2`) for active share and integrated mass; ordinary shuffle minus its matched source branch; age-stratified shuffle minus ordinary shuffle for each matched source branch; and plus-minus P mass, Q mass, normalized P+Q, and cancellation ratio. No contrast is selected after reading outcomes. The full row records retain root, generation, P, Q, delta, normalized mass, imbalance, age strata and row hashes.

The frozen invariant audit checks `delta(K+) = +0.25 delta(candidate)`, `delta(K−) = −0.25 delta(candidate)`, `delta(K0) = 0`, and equal 0.25 mean off-diagonal proposal probability. A zero P+Q denominator returns `cancellation_status=ZERO_DENOMINATOR` and a null ratio. Missing, blocked, unverified, in-progress, not-planned and censored statuses remain distinct; no value is imputed.

Each family uses paired differences with whole history as the independent unit. Its simultaneous bootstrap uses whole-history rows and a max-|t| interval across that fixed family; bootstrap intervals require at least two histories complete across the entire family. Exact two-sided sign-flip p-values are computed per contrast and Holm-adjusted within the stated family, with unavailable p-values filled by one and missingness reported. Protocol source hashes are embedded in output: `PROTOCOL.md` `0d7cedba76dc0d1a3113264c11e76c0e295e5c3a3d4806827694800e146ef1ce`; `hypotheses.csv` `04011e315bbde869e6deee279ac1f581e463cf6155d6f2fb688cf76d564680b3`.

Only synthetic bundles were used for implementation tests. No live E2/E3, family51 or family52 outcome was opened.
