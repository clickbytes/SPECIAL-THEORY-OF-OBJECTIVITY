# MG-REL-04 cheap-stage readout — 2026-12-19

**Status: completed finite-range cheap geometry and endogenous tag-composition measurements. Full G1 is unperformed.** The A4 predecessor completed all 144/144 spectral/projector cells before these runs began. The successor used the frozen [PROTOCOL.md](PROTOCOL.md), [SOURCE-MANIFEST.sha256](SOURCE-MANIFEST.sha256), [OPERATIONS.md](OPERATIONS.md), and postprocessing [cheap-results.json](cheap-results.json). All four parameter pairs, both root classes, six paired histories, four local/matched branches and twelve pure references were evaluated without a supplied global D fraction.

## Completion and qualification

- Breadth g3–g6: 204/204 histories and 1,632/1,632 cheap rows, independently audited with 408 g6 bridge-cutoff records and zero errors. [Breadth log](breadth-01.log), [breadth audit](audit-breadth.json).
- Extension g7: 204/204 histories and 408/408 additional cheap rows; three resumed admissions, 98 then 194 then 204 complete histories. No measurement failures, blocked perturbations, or changes to the protocol/code occurred. [Extension 01](extension-01.log), [extension 02](extension-02.log), [extension 03](extension-03.log).
- Combined 2,040/2,040 computed cheap rows, 816 multi-scale bridge audit records expected and present. Local branch gate counts total 190 passes out of 192 histories; two shuffled histories failed the inherited finite-size cheap gate. Pure D and pure T each pass 6/6 cheap histories. Every parameter pair and each branch is therefore eligible for the conditional full-stage plan; pure T remains the negative comparison for full G1.
- Conditional depth plan has 1,984 cells, all pending. No new spectrum, projector, or full G1 claim is made. [Depth plan](depth-results.json).

The independent extension audit is being completed at this checkpoint, and its status will be appended below. The full-stage result is explicitly unverified.

## Root forgetting and fixed-composition ordering

All quantities refer to g7. Root gap is mean D-root minus T-root active D share with 95% paired whole-history bootstrap intervals. The ordering benefit is F64(shuffle)−F64(candidate) after the 10% degree-preserving disturbance; positive means the candidate has fewer nodes in smaller-side bridge traps at cutoff 64. Parameter q controls inheritance, ε controls conditional symmetric innovation. Neither sets a target D proportion.

| q | ε | Candidate root gap (95% interval) | Balanced null predicted mean gap | Root equivalence screen | T-root mean F64 benefit (95% interval) | D-root mean F64 benefit (95% interval) |
|---:|---:|---:|---:|:---:|---:|---:|
| .75 | .10 | .48374 [.34743,.59864] | .50882 | fail | .10889 [.08145,.13981] | .15968 [.14216,.17840] |
| .75 | .25 | .15846 [.03197,.25060] | .18297 | fail | .14104 [.12872,.15535] | .16713 [.15830,.17348] |
| .50 | .25 | .01847 [−.03066,.07186] | .03233 | pass | .12739 [.11798,.13433] | .13102 [.12548,.13714] |
| .25 | .50 | .00027 [−.00263,.00310] | .000016 | pass | .02871 [.02677,.03056] | .03009 [.02583,.03405] |

The predeclared common-composition screen requires both active and cumulative root-gap 95% intervals entirely within ±.10. Cumulative gap intervals at (.50,.25) and (.25,.50) are respectively [−.03284,.07715] and [−.00256,.00306]. Both candidate pairs meet this finite-window composition screen; the slower pairs do not. At (.50,.25) the active gap contracts from .02497 at g6 to .01847 at g7. Its observed mean active D frequencies for T-root and D-root are .49432 and .51279 and cumulative frequencies are .49393 and .51358. Cumulative frequencies among its six histories in each root range .43405–.53830 and .47157–.56576. All remain well inside the predeclared minority-type threshold.

At (.50,.25) all six pairwise F64 improvements exceed +.10 in each root class after disturbance (minima .10565 and .12173). At fast innovation (.25,.50), the root fractions nearly agree but the benefits are only +.02871 and +.03009, below the predeclared +.10 ordering threshold. Thus (.50,.25) combines root equivalence and the required cheap ordering benefit in both root classes. This identifies a focused discriminator for full depth. It does not assert an interior full G1 geometry or authorize a change to the frozen full-stage ordering without a recorded addendum.

The (.50,.25) benefit survives cutoffs far beyond F64. At 5% of the g7 graph (11,197 nodes), mean disturbed benefit is .14855 [.10303,.19499] from T-root and .18580 [.13455,.22911] from D-root. At half-graph cutoff (111,975 nodes), benefit is .09109 [.02706,.15864] and .11048 [.04257,.17717]. This is a finite-window reduction in trap burden across the source cutoffs. The half-graph result of the slower primary q=.75, ε=.10 remains root-dependent, including a small negative T-root mean −.00048 [−.00129,−.00001], and must not be generalized from the promising D-root result.

## Local mechanism discriminator

The neighbor kernel's line-graph normalization generated only a small composition bias at the measured sizes. For (.50,.25), candidate-minus-balanced active D fraction difference is .00407 [.00033,.01002] for T-root and .00047 [−.00085,.00207] for D-root. The disturbed F64 advantage relative to balanced (balanced−candidate) is .00429 [.00003,.01123] and .00006 [−.00188,.00222]. The identity control, with topology-independent inheritance and symmetric flips, also passes the root equivalence screen and all cheap geometry rows. Its F64 comparison (identity−candidate) is −.00584 [−.02646,.01354] and .01334 [−.00194,.03344]. These intervals include zero. The consistent matched-shuffle benefit therefore supports an ordering effect at a fixed realized composition, while the unbalanced local topology-copy operation has shown little incremental effect over symmetric memory controls. Root forgetting and the near-.5 frequencies are compatible with the analytic symmetric-innovation null. No evidence yet establishes autonomous selection of a common D fraction driven by graph asymmetry.

At (.50,.25) the mean integrated candidate interface drift term is −.000168 (T-root), −.002472 (D-root), versus mean innovation terms +.27920 and −.30841. The mean realized-minus-conditional-drift residuals .21529 and −.17632 are non-negligible for this six-history sample and reflect early random history increments. The drift identity is an expectation conditioned on each graph and its tags, rather than a deterministic equation of motion for one sample path. The row-by-row audits check both formulations of δ and the realized active tag counts. This distinction prevents interpreting integrated expected changes as exact realized composition.

## Reproduction and limitations

See [OPERATIONS.md](OPERATIONS.md) for all capped commands and checkpoint stages. Source code/protocol SHA256 references are frozen in [SOURCE-MANIFEST.sha256](SOURCE-MANIFEST.sha256) and the evidence summary. Each original row records graph and snapshot hashes, realized composition, perturbation counts and the local drift diagnostics. The two-stage sequence manifests and exact per-block shuffle checks preserve the control matching. The six histories, four parameter settings and finite g3–g7 size window limit inference. The cheap gate includes distance power-versus-log held-out comparison, volume/exit windows and perturbation tolerances; it cannot substitute for stable spectral plateaux, complete low-mode projectors and T/random distinction under unchanged A4 criteria. No physical time interpretation is implied.

Next unresolved question: Does the (.50,.25) endogenous common-composition candidate retain complete G1 after the 10% disturbance against matched T/random and shuffle controls, and is topology-conditioned copying necessary when the balanced and identity controls are evaluated under the same complete gate?

## Final independent audit — 2026-12-19

The extension evidence audit completed successfully. It independently verified all 204 saved sequence manifests and exact stage prefixes, all 2,040 computed cheap rows, and all 816 multi-scale bridge audit records. It replayed active tag counts from the edge-index stream, checked both δ identities and drift residual accounting, verified graph/snapshot hashes, integer degree sequence, connectivity, switch fractions, and compared the 204 extension gate results against the original A1 gate implementation. Every check passed, with **zero errors, zero blocked rows, zero pending rows and zero pending bridge audits**. The audited process address-space limit was 3,221,225,472 bytes soft and hard. See [final independent audit](audit-extension.json) and [audit log](audit-extension.log).

The 1,984 planned full-stage cells remain pending. No spectral, projector or other new scientific measurements were made beyond the completed cheap stage.
