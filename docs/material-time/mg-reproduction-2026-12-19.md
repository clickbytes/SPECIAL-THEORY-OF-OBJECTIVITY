# MG01 reproducibility audit — 2026-12-19

**Status:** REPRODUCED / COMPUTED; all 14 artifact replays and independent small-system controls complete. Source revision `f958ecc3deb1ab7de682359d01733fb88bff01ce`. The originating protocols and archived outputs remain the evidence baseline.

## Findings

- **REPRODUCED (numerical method):** the 21 reversible graph/joint lifts retain their positive gaps and all reported pass gates. Equilibrium statistics and protected spatial multiplet class counts agree. The environment is Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3, pytest 8.3.5, SymPy 1.13.3. CPU affinity 0,1 and single-thread OpenBLAS/OMP/MKL/NumExpr limit this packet's concurrency.
- **COMPUTED (new diagnostic):** single-vector ARPACK with `k=4` and `which='SA'` can omit vectors inside an exactly degenerate low-lying eigenspace while producing small residuals. For graph-only `n=6,m=6,b=2`, the archived first three positive eigenvalues are all near `5.3155810572e-5`. The replay includes `5.9408786773e-5` as the fourth total eigenvalue. Independent dense diagonalization of the same generator, using a separately assembled diagonal similarity, gives the lower positive value with multiplicity **five**. The first six total eigenvalues contain the zero level and five copies of the first positive level. The gap survives.
- **DERIVED / COMPUTED:** at `K=0`, `r=.25`, the `n=5,m=6,b=.25` joint lift factorizes into a graph generator and independent spin flips. The exact product rule is `lambda_joint = r * lambda_graph + (1-r) * 2*l/n`, with spin multiplicity `binomial(n,l)`. Dense graph diagonalization finds four copies of `0.0753247370550874`; hence the joint gap `0.0188311842637719` has multiplicity four. Archive's fourth eigenvalue `0.0271543314130579` omits a lower-level vector, whereas replay includes the gap value but still truncates the multiplet. The observed gap and the equilibrium-versus-dynamics result survive. Use a complete isolated spectral projector (with block or oversampled solver and multiplicity checks) before measuring mode weight or making a symmetry claim; small residuals establish approximate eigenpairs but cannot establish completeness.
- **COMPUTED (cross-platform numerical sensitivity):** the projected-cone four reported maximum slope relative errors differ by `1.4e-9` to `4.3e-9` in absolute terms, consistent with subtraction/cancellation in finite-k eigenvalue slopes. All are in the range `5.5e-8`–`5.9e-8`, below the fixed native regression gate `1e-4`. The analytic splitting and positive mode gates survive.
- **REPRODUCED (independent enumeration):** a pure Python enumeration of connected labelled graphs with n=m=4 yields 12 graphs with degree sequence `(1,2,2,3)` and F=-6, and three graphs with degree sequence `(2,2,2,2)` and F=4. For b=.25 and K=-.5 the 240 graph-spin states give Z=283.0090002097868, mean F=1.7940505018275654 and M²=.0920499371836516. The native implementation yields mean F=1.7940505018275745 and M²=.09204993718365193. The independent enumeration does not derive extended geometry or a physical clock.

## Reproduction method

From the repository root:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
taskset -c 0,1 python -m pytest -q tests
```

**Actual result:** 212 passed, 2 skipped in 58.24s. The two data-dependent closed-fit tests require `CLOSED_FIT_DATA`, which is not configured. No external data or submodules were acquired.

The following commands were run from `docs/material-time/` under the same environment and CPU affinity, with each stdout redirected to a separate file for JSON comparison against the archived outputs:

```text
joint_dynamics.py controls   → joint-controls-results.json
projected_cone.py            → projected-cone-results.json
joint_dynamics.py equilibrium → joint-equilibrium-results.json
matter_topology.py           → matter-topology-results.json
graph_symmetry.py            → graph-symmetry-results.json
joint_dynamics.py graph      → joint-graph-results.json
joint_dynamics.py joint      → joint-joint-results.json
relational_events.py         → relational-events-results.json
relational_mh.py             → relational-mh-results.json
relational_exact.py          → relational-exact-results.json
relational_multiscale.py     → relational-multiscale-results.json
relational_degree.py         → relational-degree-results.json
relational_local_rewrite.py  → relational-local-rewrite-results.json
replay_organization.py       → relational-organization-results.json
```

No archived artifact was overwritten. Floats were compared using a diagnostic tolerance of `abs_tol=1e-10, rel_tol=1e-8`; native scientific gates retain their own thresholds. JSON keys, lists, integer counts and Boolean flags were compared exactly. The diagnostic tolerance is an audit method rather than a retrospective change to the original protocol.

### Independent dense cross-check

Reuse only the graph-state enumeration and proposal list from `joint_dynamics`; independently assemble the generator and diagonalize via dense LAPACK instead of calling `lift`.

```python
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from joint_dynamics import ensemble, graph_moves

def dense_graph(n, m, b):
    E, I, G, A, feat, _ = ensemble(n, m)
    i, j, q, rev = graph_moves(n, m, E, I, G, A)
    logweight = b * feat[:, 0]
    W = np.exp(logweight - logweight.max())
    p = np.minimum(q, (W[j] / W[i]) * rev)
    T = coo_matrix((p, (i, j)), shape=(len(G), len(G))).toarray()
    H = np.diag(T.sum(axis=1)) - T * np.sqrt(W[:, None] / W[None, :])
    assert np.max(abs(H - H.T)) < 1e-12
    return eigh(H, subset_by_index=[0, 12], eigvals_only=True, driver='evr')

print(dense_graph(6, 6, 2))
print(dense_graph(5, 6, .25))
```

### Independent exact small-system enumeration

```python
from itertools import combinations, product
from collections import Counter
from math import exp
n = m = 4
edges = list(combinations(range(n), 2))
counts = Counter()
weights = weighted_F = weighted_M2 = 0
b, K = .25, -.5
for E in combinations(edges, m):
    seen = {0}
    for _ in range(n):
        seen |= {v for a, c in E for u, v in [(a, c), (c, a)] if u in seen}
    if len(seen) != n:
        continue
    A = {a: {c for c in range(n) if tuple(sorted((a, c))) in E} for a in range(n)}
    triangles = sum(all(e in E for e in combinations(t, 2))
                    for t in combinations(range(n), 3))
    F = sum(2 if len(A[a] & A[c]) == 2 else -len(A[a] & A[c])
            if len(A[a] & A[c]) >= 3 else 0 for a, c in edges) - 6 * triangles
    counts[(tuple(sorted(map(len, A.values()))), F)] += 1
    for s in product([-1, 1], repeat=n):
        S = sum(s[a] * s[c] for a, c in E)
        w = exp(b * F + K * S)
        weights += w
        weighted_F += w * F
        weighted_M2 += w * (sum(s) / n)**2
print(counts, weights, weighted_F / weights, weighted_M2 / weights)
```

## Source evidence and limitations

[Relational organization](relational-organization-readout.md), [joint dynamics](joint-dynamics-readout.md), [graph symmetry](graph-symmetry-readout.md), [fundamental scale](fundamental-scale-readout.md). The same solver replay establishes reproducibility in this environment. The independent dense check shares the graph enumerator and proposal list, and therefore verifies the spectral solver rather than every model implementation detail. The separate exact n=4 calculation verifies the finite enumeration and weighting. No new physical mechanism, observed scale or empirical universality claim is established.

## Final replay outcome

**REPRODUCED.** All 14 commands exited successfully. One event-order output is byte-identical. Ten further outputs differ only within the diagnostic numeric tolerance. The remaining three are the two degenerate spectrum cases and the cancellation-prone projected slope error described above. All frozen scientific Boolean gates and integer counts agree. The original held-out geometry results are reproduced exactly at the decision level: organization 0/72, local degree 0/24 and local rewrite 0/24, total **0/120**.

| Artifact (results JSON) | Archived SHA-256 | Replay SHA-256 |
|---|---|---|
| graph-symmetry-results | `e4c87197f3c2807e6021d588e91027ea5fdf26660fd608b4151c1f2ff0af443d` | `a37c69b3413a91cf7660337c09e2f653d1eaaa61c25ed1f7153e3c4b688ae947` |
| joint-controls-results | `c78cfd19df6ba02d8d87aa10d9f30fcf86d9681e8de47410f166fb974e7dbd8c` | `0104ebf463f8040cd68034f5f3196edb009bbc2ca9dabed1dc34bdfffc4cf1c3` |
| joint-equilibrium-results | `f86ee7e25a518a29de3e3f5d6d26b27ab0f110e78db4aa018fe521d81c64de75` | `78838f9471207b3ecc9fcfad0286be7943dd71325fb88a42ac1768a0060859cf` |
| joint-graph-results | `3c97c7f07c515a3f9007207ba47357c77a586367f4a28db9c1be85eec25ce058` | `d5302c5acc3876044d966be5ae9840e5ae22f9261656f6f854956c24c63590ed` |
| joint-joint-results | `f533e6619da09621cc6b7474835d558feb213a475ffda7be585b0d537ecdc865` | `c8f521f70a806b69c77ad215a7128c6b5e9870622c9eabc84cc57b6f2ad38b18` |
| matter-topology-results | `e4f24285638d8b285cceab81dc08be24749996ef03be2c4bf289fa249e35fd7c` | `80aad3c677814f839398f30a05e04420bdb60d789344ef3cf49cdcab6bc9dcb5` |
| projected-cone-results | `8f9a47bcbeca7b67ba78d7cffec2079812daf3e95a6d4359d488f60552f6a305` | `163ecf309475382d862790d56e2739b5052fdf487b3a1486838684b6d628ecaa` |
| relational-degree-results | `5d999b2055c02597bd252387e6ed6257198c00717bb7b53c24450e49b163d132` | `d0de6c767b1e6943fc6a51f2de200dd3bb512eef73fc1e5c122fcbe6d9d3df41` |
| relational-events-results | `c1103fb99770b52b5f48ba857d150276e78a2c4a59c746d9f6358e9c10a15344` | `c1103fb99770b52b5f48ba857d150276e78a2c4a59c746d9f6358e9c10a15344` |
| relational-exact-results | `fc3fe9f99e263c2d87ca4f6b70d5d7d35db7097bd17449ee3932101868f5a9aa` | `b81caa253f81ad013a8f266d0f390786e1fdd4b7da3ceac8a9b7032a910065b7` |
| relational-local-rewrite-results | `889ab669f9bde8a200ef5b3aa697e22c92dc8439aaaa3435140e0d783a354b8e` | `ad310d40bc5e91c1f6ebf4a2cb2430b7f3dc5d425fb7f1652a32da32aa272aa2` |
| relational-mh-results | `c434e2533a4a998c8a51629af91ede675c58dd0a0649855955cba8a79cc730a3` | `4dd1adb726774934d855676c720f610275eafd8c76b81f81e161bd4458505523` |
| relational-multiscale-results | `b86e91fb5c031c621132a615886a875e9a049ac5fbd98024bd0457d981f4d37c` | `65a4b26c06701b2fc134cfcc2def00e9e8c4354ccf2f812100dd910fbe782d6c` |
| relational-organization-results | `2c335275dcb29f60eb1860547be23707317933022f9f56d038c08d01c09e16cc` | `2c15acb8991dcd3299359dab237468406cf84395f88fedf21963515aced9b71f` |

Replays ran from 10:50:11 to 10:53:32 UTC (3 min 21 s); organization was the longest command at 135 s. Replay files and logs were retained locally in `/tmp/mg01-replay/` during this session. They are regenerable from the commands and source revision above. The source-owned evidence supports proceeding to explicit alternative local-rule design. The configuration-space gap remains distinct from any physical mass or time scale.
