# Which properties survive local growth?

A universal geometry across all TD schedules is too broad for marked-terminal growth and synchronous relaxation, while the registered mixed-grammar comparison of dimensions remains open.

20 December 2026 · [Previous review](../RETROSPECTIVE-5182.md) · [Registered hypotheses](../hypotheses.csv) · [Proofs](transport/PROOFS.md) · [New paired tables and exceptions](transport/RESULTS.md) · [Input hashes](INPUTS.sha256)

This is a deduction and secondary analysis of published data from 46764045, with [additional comparisons](transport/DESIGN.md) fixed at 292def44. Three reviewers split the composition, feedback and grammar checks. The coordinator derived the weighted bridge recurrence, terminal bounds, spectral distribution comparison and cumulative envelope, and verified the reversal by rational elimination. The analytical statements apply under the assumptions below. Reusing the data does not increase sample sizes.

## Four distinctions that change the interpretation

### 1. Small remaining root influence is forced at g7

At q=.50 and a=b=.25, a uniform-edge TD candidate grown from one edge retains some information about its initial tag. The table bounds the **population mean D-share contrast, D root minus T root**, before any perturbation. These are mathematical enclosures in percentage points, not sample confidence intervals.

| Size | Active share | Cumulative share | What follows at the 10-point margin |
|---|---:|---:|---|
| g4 | 13.77 to 18.66 | 14.90 to 19.70 | Both above the margin |
| g5 | 6.76 to 12.18 | 7.45 to 12.82 | Undecided by these bounds |
| g6 | 2.67 to 8.40 | 3.08 to 8.77 | Both positive and inside |
| g7 | 0.2895 to 6.1774 | 0.5289 to 6.3992 | Both positive and inside |

[Active derivation](composition/README.md) · [Cumulative identity](transport/PROOFS.md) · [Outward-rounded data](transport/cumulative.csv). The upper bound on the absolute limiting superior of each contrast is 13/424, about 3.07 points. It permits both decay to zero and persistence below the bound. A sample path can lie outside these mean bounds.

Eight pilot histories give an active gap of 3.244 points at g7. In [96 reconstructed paths](composition/result.json) across six kernels, the candidate mean difference decomposes into 3.233 points from the identity rule's contraction, −0.109 from discounted conditional copying drift and +0.119 from sampling residuals (rounding applies). Balanced, identity and K0 share the same mean law here. Thus a mean close to 50% is weak evidence for a special topological attractor. The [E1 ordering advantage](../E1-GROWTH-READOUT.md) concerns a different contrast, candidate versus shuffled growth after disturbance. It cannot be attributed solely to the small mean copy drift.

### 2. A rare connection can have large consequences

![Impact of matched rewirings on bridge statistics and the normalized spectral gap](transport/bridge-effects.png)

In REC05 passive replay the short and long graphs differ by just 20 of 7,776 edges at g5. Comparing those arms holds the future motif choices fixed. The geometric mean gap ratio was 3.053 [2.610, 3.615], close to the [active result](../SHORTCUTS-REPORT.md) of 3.048. At the same time the difference between average heat return probabilities is bounded by 10/N at every time, at most 0.161 percentage point here. The restriction to a fixed number of paired endpoint swaps matters. This conclusion cannot be transferred to fresh rewiring of a fixed fraction at every size.

The share of bridges differed by only 0.277 percentage point. Yet the expected number of bridges separating two degree-weighted random vertices fell from 11.80 to 6.07. A [closed recurrence](transport/PROOFS.md) explains how those effects can coexist. For fixed starting graphs and common choices the signed expected difference of bridge fractions decays like M^(−4/5) for unequal initial counts. The signed difference in expected separating bridges grows in magnitude like M^(1/5) for unequal initial weighted cut sums. Those conditions concern different initial statistics. The result predicts neither the gap ratio nor growth of the relative contrast.

### 3. Even a very consistent average can hide a reversal

In REC05 all 32 paired histories averaged over roots favored long links. Yet **history 12 with D root** had a smaller gap for long links at g3, g4 and g5 in active and passive arms. At g5 the active reduction was 10.90%. [Rational inertia counts](transport/certificate.json) verify all six strict comparisons. The passive reversal occurs even with fewer separating bridges, unchanged F64 and identical largest single-bridge mass. In history 20 with D root the signs are reversed the other way. This refutes a deterministic ordering by distance or by this bridge statistic. The average finding remains intact.

A second issue concerns feedback. [Replaying the first disagreement](feedback/README.md) shows that in REC05 long-arm history 32 with T root, the ordered neighbor tags were 0111 and 1011. The probability of a D choice was identical. Reusing the same neighbor rank could still change the birth. The final active gap was 13.53% below passive. The first discrepancy identifies coupling sensitivity. It cannot assign the whole final change to rank order. Near-one mean active/passive ratios cannot establish that feedback is always absent.

### 4. Equal local counts do not guarantee equal large-scale behavior

Even without rewiring, the two motifs preserve exactly the same numbers of vertices, edges, degree-two and degree-three vertices and independent cycles. The [grammar proof](grammar/PROOF.md) gives identical bridge slots with different bottleneck sizes after just three replacements. For a common motif per synchronous round the inverse normalized gap is bounded above and below by constants times M times terminal resistance. Thus its exponent is 1+log(2)/log(6) for pure T and 1+log(3)/log(6) for pure D.

The [asynchronous proof](transport/PROOFS.md) concerns another observable. For single-edge uniform growth the marked-terminal distance grows with exponent 1/5 almost surely for pure T. The lower limiting exponent is at least 1/4 for pure D. No fit or claimed exact D exponent is required. The initial terminals are special vertices. These controls do not establish dH, ds or dw for the mixed recursive class.

## Consequences for the research decisions

| Question | Status after this analysis |
|---|---|
| U0 | Historical reconstruction retained. |
| H1, H2 and U1 | Analytical population bounds for two H1 measurements in a specific model. G1 and fresh confirmation remain incomplete. |
| H3 | The [pilot sign-reversal review](../e2-e3-readout/COMPLETE-PILOT-656-REVIEW.md) remains inconclusive. The finite copy contribution is isolated in expectation. Geometry can change even with small composition drift. |
| H4 and U2 | Broad terminal and synchronous gap invariance have explicit counterexamples. The registered cross-grammar exponent and curve test is still open. |
| H5, H6 and U4 | No evidence here decides criticality or a characteristic physical length. The weighted bridge effect scales with graph size. |
| H7 and U3 | No propagation release. Mean return and slowest decay are distinct summaries. |

For MIDDLEGROUND, separate bulk spectral behavior from the lowest modes in future comparisons. For SEED, the unit graph has no dimensional calibration or independent quantum prediction. No native claims in another project change. These proofs have not been assessed for priority in the literature.

## Most informative next comparison

Keep the [three-distance feasibility work](../SHORTCUTS-FLOW.md). Before inspecting gaps, require a common set of deleted slots and assess overlap in the post-rewiring weighted cut statistic Z. Compare short and long choices at similar Z, and different Z within each feasible distance band. Treat this as a designed comparison of interventions. Conditioning retrospectively on Z could select atypical graphs and cannot by itself identify a direct causal effect. If the design is infeasible, retain that outcome. Compare shared quantiles of the conditional D probability with shared neighbor ranks. Freeze the matching tolerances and g6 predictions on new histories. The [analytic passive forecast](transport/RESULTS.md) is a separate check of the implementation, not a held-out test of the active gap.

## Reproduce

From this directory run `bash reproduce.sh`. The [script](reproduce.sh) checks 111 input hashes, stages only those inputs and analysis files in a temporary directory, regenerates the outputs, verifies their hashes and runs the deduction tests. It uses no live queues or validation histories. Byte equality is targeted on Linux with Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3 and Matplotlib 3.10.1. Font, BLAS and plotting changes can affect hashes. See [manifest](EVIDENCE.sha256) for all analysis files. The first isolated replay omitted four dependency files from the copy list, causing a verification failure. They are included in the corrected manifest.
