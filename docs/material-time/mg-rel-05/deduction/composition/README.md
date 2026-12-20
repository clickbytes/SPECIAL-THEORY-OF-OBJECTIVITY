# Composition memory under symmetric copying

The candidate retains a strictly positive expected D-root minus T-root active D share at g7, even though its mean gap must be below 0.062 in this model.

This is a mathematical prediction for uniform-edge TD growth from one edge at q = 0.50 and a = b = 0.25, with independent ideal random choices at each event. No shuffle, shock, conditioning on successful trajectories, or change of schedule is allowed in the bound. The separate numerical replay is descriptive and uses eight published paired pilot histories. Neither result decides whether geometric or spectral memory survives.

## Exact decomposition

Use the [growth rule](../../runner.py), [identity calculation](../../E2-IDENTITY-ROOT-MEMORY.md) and [mechanism review](../../e2-e3-readout/COMPLETE-PILOT-656-REVIEW.md). At event t write M = 1 + 5t, X for the active D share, A for the selected parent tag and Y for its replacement tag. Then ΔX = (6Y − A − 5X)/(M+5). Let U,V be kernel T→D and D→T probabilities after averaging the row of a uniformly selected edge, before applying inheritance and innovation gates. The additional conditional copy increment relative to identity equals

    6(1−q)/(M+5) [(1−(a+b)/2)(U−V) + (b−a)(U+V)/2].

For the candidate, δ = U−V is the sum of (1/k_T − 1/k_D) over unordered unlike incident edge pairs divided by M, where k is the corresponding line degree. Set δ = 0 on the single edge. The kernels candidate, balanced, identity, K+, K− and K0 have U−V = κδ with κ = 1, 0, 0, 1/4, −1/4 and 0 respectively. This follows by subtracting the reverse off-diagonal probability on every unlike pair. For asymmetric gates even a symmetric nontrivial kernel can change the mean via U+V.

At the symmetric focus define α_t = 1.5/(M+5), C_t = 2.25κδ_t/(M+5), and η_t = ΔX_t − E[ΔX_t | history through t]. The conditional mean increment is α_t(1/2−X_t) + C_t. Write P(s,t) for the product of (1−α_j) from j = s to t−1. Iteration gives

    X_t = 1/2 + (X_s−1/2)P(s,t) + F(s,t) + R(s,t)
    F(s,t) = Σ_{s≤j<t} P(j+1,t) C_j
    R(s,t) = Σ_{s≤j<t} P(j+1,t) η_j.

The conditional expectation of R given the history at s vanishes at fixed t. Two processes begun from that state, candidate and identity, therefore differ in conditional mean by E[F_candidate(s,t) | history at s]. Observed path differences also contain noise. Conditioning on future graphs would invalidate this argument. Discounting matters because subsequent innovation contracts earlier copy increments. If |δ_j| ≤ d almost surely throughout the continuation, this mean difference is bounded by 1.5d(1−P(s,t)) by telescoping. The pathwise absolute bound in the replay sums discounted |C_j| along each realized history.

Balanced, identity and K0 have the same expected active composition at every event. Their X converges to 1/2 in mean square. Indeed P(s,t) decays as t^−0.30 at fixed s. Distinct η terms are orthogonal with variance at most 49/[4(M+5)^2] by the conditional range of 6Y−A. The discounted variance sum tends to zero by summability and pointwise decay. For candidate, E|δ_t| → 0 would suffice for the same conclusion by splitting F at a fixed late s and applying the telescoping bound in expectation, since F is bounded. We do not assume or establish this premise.

## A uniform TD envelope without a cancellation assumption

A vertex u born in either TD motif has fixed degree d = 2 or 3. Each of its d incident positions initially has the same tag. Upon every replacement its new neighbor has degree 3. Consequently, if two positions at u are both refreshed their reciprocal line degrees agree. If neither is refreshed their tags agree. A contribution to δ requires one position i still untouched since u was born and another position j refreshed. Each nonzero contribution occurs in just one orientation.

Assign every ordered pair i,j of distinct positions at birth weight

    w = 1/(d+degree(original neighbor at i)−2) − 1/(d+1) ≥ 0.

While i is untouched call the pair live. Write S for the live weight and Z for live weight with unlike current tags. Then M|δ| ≤ Z by the triangle inequality. Initial leaves have no pairs. Old vertex degrees and the weights of surviving pairs remain fixed.

For new vertices the sum of birth weights is at most 1 plus 1/3 per old endpoint that is a leaf. To check this, an internal 2–2 edge contributes 1/3 in total, a 3–2 edge contributes 1/6 and a 3–3 edge contributes zero. T has one 2–2 and two 3–2 edges, D has four 3–2 edges. Each of the two external contacts contributes at most 1/6 for an old endpoint of degree ≥2, or 1/2 for a leaf. The two seed leaves give expected leaf incidence 2/M per uniform draw, including the first draw.

For a live pair let z indicate unlike tags. Selecting i deletes the pair. Selecting j exposes a parent of line degree ≤4 with at least one adjacent tag matching i. Inheritance and flip contribute 0.5z + 0.125(1−z) to the probability of unlike tags after refresh. A copy adds at most 0.375 × 3/4. The total is at most 13/32 + (3/8)z. No independence between different pairs is needed. Newly created pairs start with z = 0. Thus conditional next-event expectations satisfy

    E[S' | state] ≤ (1−1/M)S + 1 + 2/(3M)
    E[Z' | state] ≤ (1−13/(8M))Z + (13/32)S/M.

Start both upper sequences at zero. At M = 1 the negative Z coefficient multiplies exact zero. All later coefficients are nonnegative. From any later observed state the same iteration can start at its actual S,Z. With bars denoting the upper sequences, the envelope for E|F| starts at zero and updates as

    B' = (1−α_t)B + 2.25 Zbar/[M(M+5)].

From the seed Sbar = M/6 + 2/3 after the first event. Substitution gives Zbar ≤ 13M/1272 + 1/6 by induction. Hence limsup E|δ| ≤ 13/1272. The contracting weighted average for B gives limsup B ≤ 13/848. The expected D-root minus T-root gap lies in [P(0,t)−2B, P(0,t)+2B], so its absolute limsup is at most 13/424. This bound leaves possible persistence below that level open.

At g7 the [finite envelope](envelope.csv) gives **[0.00289555, 0.06177376]** rounded outward. This interval bounds the population mean contrast. Individual realizations and sample means can lie outside it. Exact disappearance at g7 is excluded under these assumptions. A small nonzero gap can still meet a practical equivalence margin. The bound uses active shares only.

## Replay of published observations

[Results](result.json) cover histories 201–208 in sequence, each with roots T then D. The 96 paths share histories across kernels. The table gives g7 sample means of D-root minus T-root differences. The common analytical identity gap is 0.032334655.

| Kernel | Observed gap | Discounted F gap | Residual R gap | Largest single-path discounted absolute sum |
|---|---:|---:|---:|---:|
| candidate | 0.03243732 | −0.00108547 | 0.00118814 | 0.00135156 |
| balanced | 0.03265880 | 0 | 0.00032415 | 0 |
| identity | 0.03825071 | 0 | 0.00591605 | 0 |
| K+ | 0.03635340 | −0.00029024 | 0.00430898 | 0.00033929 |
| K− | 0.03852890 | 0.00029549 | 0.00589875 | 0.00033953 |
| K0 | 0.03772112 | 0 | 0.00538647 | 0 |

For candidate the undiscounted copy gap was −0.00473669. Its discounted gap ranged from −0.00218229 to +0.00165833 across histories. The observed root gap ranged from −0.06895505 to +0.07927169. Opposing mean F and R nearly cancel here. Differences between sample means of the zero-forcing controls illustrate why raw arm differences cannot isolate a predictable topology effect. The pilot supports no new significance decision or asymptotic extrapolation. A sharper next question is whether signed contributions from still-original T and D edges cancel in expectation as graph size increases.

## Reproduction

Run in this directory with NumPy and pytest installed. The [frozen 656 bundle](../../e2-e3-readout/complete-pilot-656.json) supplies metadata hashes for the 96 g7 sidecars. Replay checks each hash, every parent tag, active shares, raw cumulative copy contributions and decomposition closure at all 480 checkpoints. Nonzero-coefficient kernels also check endpoint δ. The tests compare 240 overlapping [E1 observations](../../e1-growth-readout/e1-growth-raw.csv), enumerate gate cases, both motif weight budgets and all applicable local mismatch counts. No growth or seed release is performed.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python decompose.py
python envelope.py > envelope.csv
python -m pytest -q test_decompose.py
sha256sum -c SHA256SUMS
```
