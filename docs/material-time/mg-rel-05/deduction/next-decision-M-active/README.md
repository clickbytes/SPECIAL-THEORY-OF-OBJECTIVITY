# Active growth can preserve the passive mean while violating common-birth sampling

**Evidence status: exact conditional identities and small finite counterexamples.** Two seven-edge graph pairs, both with identical vertex degrees between arms, were examined by exhaustive rational probabilities. A frozen first fixture yielded zero signed mean birth forcing for every shared tag vector, despite pathwise mismatch in 124 of 128 cases. A separately frozen switch between heads of different degrees yielded nonzero mean forcing for 96 of 128 shared tag vectors. Partial agreement of initial expected composition does not ensure the passive prediction at later steps.

## Exact forcing law

Write Δ for far minus local. Let M increase by five at each replacement, and let p be conditional probability of a T birth after averaging the uniform physical parent over current slots. Let f_M = E[p_far − p_local] conditional on the initial graphs. Reuse the [one-step bridge identities](../transport/PROOFS.md). For an arbitrary adapted active motif rule, linearity gives

    μ_B(M+5) = (1+1/M) μ_B(M) + f_M
    μ_Z(M+5) = (1+11/M) μ_Z(M) + (16M+32) f_M
    μ_S(M+5) = (1+11/M) μ_S(M) + 10 μ_B(M) + 7(2M+3) f_M.

Here μ denotes the expected signed difference. A common physical slot schedule is permissible but not needed for these mean recurrences. The paired graphs have the same size, each marginal parent is uniform conditional on the joint past, and the TD motif is chosen without future draws. A T stem partitions off original degree volume seven. Its immediate contribution to B,S,Z is 1, 7(2M+3), and 16M+32 respectively, independent of the selected slot. Other bridge contributions depend on which slot is selected but their *increment due to motif choice* is independent of T versus D.

For A_a(m,M) = product of (1+a/j) over j=m,m+5,...,M−5, iteration gives

    μ_B(M) = A_1(m,M) ΔB(m) + Σ_j A_1(j+5,M) f_j
    μ_Z(M) = A_11(m,M) ΔZ(m) + Σ_j A_11(j+5,M) (16j+32) f_j
    E[ΔU(M)] = [μ_Z(M) − (2M+1) μ_B(M)] / (2M²).

Zero f_j at every step suffices for passive mean prediction at every size and is necessary for the B mean identity at every successive size. At a single size different forcing terms may cancel. A stronger condition, equality of both conditional probabilities at every attainable pair state, ensures zero expected forcing regardless of distribution of histories. Pathwise common births ensure both immediate T sources cancel and the aligned canonical signed genealogy can remove common pendant subtrees. Probability equality alone does not ensure common births or the genealogy distribution.

For the candidate rule define x as T fraction, n as the uniform-slot average of its neighbor's T probability (self for an empty neighbor list), and δ=n−x. With inheritance q and symmetric innovation ε,

    p = x + (1−q) [ε(1−2x) + (1−ε)δ]
    Δp = [1−2(1−q)ε] Δx + (1−q)(1−ε) Δδ.

At q=.50 and ε=.25 this becomes Δp = 0.75 Δx + 0.375 Δδ. Equal active composition allows topology to contribute directly through Δδ. The active T count C changes by 6Y−A where Y is birth indicator and A is parent tag. Consequently E[x'|past]=x+6(p−x)/(M+5).

For any symmetric row-stochastic copying matrix (balanced or identity at symmetric innovation), its column sums are one. Thus n=x, and equal initial active fractions imply equal expected fractions at every later size by the linear recurrence. This yields zero expected forcing and the passive **mean** prediction for B,Z,U even though active arms may have unequal births on individual paths. The matrix may itself vary with configuration; its stochastic symmetry must hold at each step. Asymmetric innovation alters the copying weight conditional on parent tag and needs a separate derivation. No passive variance or pathwise bridge cancellation claim follows in the balanced case.

## Exact examples

The common short fixture has B=1, S=49, Z=64. Each long fixture has no bridges. For both pairs, all 128 shared slot tag assignments were enumerated at one step, and five prespecified patterns at two steps. The active rule uses common physical slot and neighbor quantiles. T is represented by 1 here, while native code uses 0.

| Design | Shared assignments with unequal p | Equal p but nonzero mismatch | Identical births |
|---|---:|---:|---:|
| Equal-degree exchanged heads | 0/128 | 124/128 | 4/128 |
| Different-degree exchanged heads | 96/128 | 30/128 | 2/128 |

Example 1. Only slot 6 has T in the first fixture. Marginal p is equal, paired actual births differ with probability 1/14, and E[ΔB']=-8/7 exactly as passive. Two-step forcing remains zero for this selected pattern despite mismatch probability 367/5376 at the second step.

Example 2. Only slot 0 has T in the different-degree fixture. Δp=-1/112, mismatch probability 1/112, and E[ΔB']=-129/112 instead of passive -8/7. At the second step mean forcing is -157/21504 and E[ΔB'']=-26989/21504 instead of passive -26/21.

Example 3. Only slot 6 has T in the different-degree fixture. First-step mean forcing is zero. At the second step it is -1/5376, changing mean B from passive -26/21 to -317/256. Equal composition at the first state and even zero first-step source do not suffice later.

All 256 one-step comparisons and all successor states of the ten selected two-step cases satisfy the rational mean recurrence. Every ordered pair of forced motifs at all seven physical slots of both fixtures reproduces the immediate signed source difference. The case with equal p but unequal actual motifs rejects using the passive canonical sampler as a generic active sampler. Mean forcing different from zero rejects applying the passive mean law to candidate growth without additional conditions.

## Implication for T/E3

Log the paired active fraction, δ and expected source at every measurement checkpoint (integrate over every event for exact forced recurrence), using the unshocked and shocked active graphs' own configurations. A practical diagnostic compares measured signed means to (a) passive prediction and (b) passive prediction plus recorded weighted source terms. Pointwise source equality is a sufficient but strong condition; cancellation in expectation calls for repeated paired histories. Balanced or identity at symmetric innovation is an analytic mean control. Repeating canonical sampling on fixed starts cannot validate active covariance. Random paths or full graph continuations are required for that target.

## Reproduction

[Original freeze](PROTOCOL.md) at commit `77e2d5b659`, [amendment](AMENDMENT-01.md) at `2cb1f78c05` after the first result and before the second readout. [Original integer/rational evidence](results.json), [distinct-degree evidence](endpoint-results.json). The direct deletion routine is separate from the native low-link solver. Results concern two fixed six-vertex graph pairs and exact conditional probabilities, no extrapolated active scaling exponent.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c FREEZE.sha256
sha256sum -c AMENDMENT-01.sha256
python active.py | cmp - results.json
python endpoint_case.py | cmp - endpoint-results.json
sha256sum -c EVIDENCE.sha256
```
