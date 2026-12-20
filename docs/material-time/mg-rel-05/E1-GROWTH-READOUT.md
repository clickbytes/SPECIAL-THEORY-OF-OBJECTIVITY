# E1 Growth Readout (Exploratory)

**Status:** exploratory E1 growth/cheap endpoints only. This report does not make a depth/G1 or final hypothesis conclusion.

## Scope and evidence

The readout includes all eight preregistered history blocks (201–208), family50 growth rows only, and generations g3–g7. The coordinator's verified state audit covered 80/80 E1 growth rows with zero errors. This analysis consumes 400 growth JSON records, matching base metadata for their snapshots, and 32 g7 10%-disturbed cheap artifacts: 832 verified inputs total. The script rechecked release ledger hashes, the frozen code hash, each campaign state, and each consumed artifact against its output manifest. It did not read family51/52, depth endpoints, or blind/confirmatory results.

The raw CSV preserves each history × root × kernel × generation value. Active D share uses active local edge tags; cumulative D share is the observed D substitution count divided by total substitutions. Root gap is root0 minus root1. Candidate versus balanced/identity is paired within history and root, then averaged across the two roots. The F64 contrast is **F64(shuffle) − F64(candidate)** at 10% disturbance, paired within history and root. All 83 listed contrasts use 10,000 whole-history bootstrap replicates (seed 20261222); simultaneous 95% intervals use the max absolute centered bootstrap t across the fixed contrast family (critical value 2.6851754427244). The pointwise intervals are descriptive alongside the simultaneous intervals.

## Selected results

At g7, active and cumulative root gaps (root0 minus root1) are negative by about 3.2 and 3.5 percentage points for candidate. Their simultaneous intervals include zero:

| Contrast | Mean | Simultaneous 95% interval |
| --- | ---: | ---: |
| Candidate active root gap | -0.03244 | [-0.07573, 0.01086] |
| Candidate cumulative root gap | -0.03485 | [-0.08139, 0.01169] |
| Balanced active root gap | -0.03266 | [-0.07640, 0.01109] |
| Identity active root gap | -0.03825 | [-0.08831, 0.01181] |

Candidate-minus-balanced and candidate-minus-identity g7 differences are small in this readout, with simultaneous intervals spanning zero:

| Contrast | Mean | Simultaneous 95% interval |
| --- | ---: | ---: |
| Active, candidate − balanced | 0.00044 | [-0.00057, 0.00144] |
| Active, candidate − identity | -0.00064 | [-0.00436, 0.00307] |
| Cumulative, candidate − balanced | 0.00047 | [-0.00058, 0.00152] |
| Cumulative, candidate − identity | -0.00063 | [-0.00458, 0.00333] |

The preregistered disturbed F64 contrast is positive for each root and pooled across roots:

| Contrast | Mean | Simultaneous 95% interval |
| --- | ---: | ---: |
| F64(10%, shuffle) − F64(10%, candidate), root0 | 0.12497 | [0.12082, 0.12912] |
| Same, root1 | 0.13230 | [0.12418, 0.14043] |
| Same, pooled within history across roots | 0.12864 | [0.12556, 0.13171] |

At g7, the minimum minority fraction across history/root for candidate, balanced, identity, and shuffle branches ranges from 0.4595 to 0.4589 for active composition and 0.4568 to 0.4539 for cumulative composition. Pure-T and pure-D reference branches have zero minority by construction; these are composition references, not mixed-branch failures.

## Limits

These are exploratory finite-history summaries with eight independent history blocks. The intervals do not establish equivalence or a final hypothesis result. The root-gap intervals remain compatible with zero. No depth/G1 result, confirmatory or blind inference, threshold adjustment, or parameter change is included. Raw per-history rows and the complete fixed contrast family are retained in the output artifacts.

## Reproduction and hashes

From the worktree root:

```sh
python -m pytest -q docs/material-time/mg-rel-05/tests/test_e1_growth_readout.py
python docs/material-time/mg-rel-05/e1_growth_readout.py --outdir docs/material-time/mg-rel-05/e1-growth-readout
```

SHA-256:

- Readout script: `1fd6f883e44f4a24ba8e6438e34e11833a5e236f43b6d51d2da1862b01550ecd`
- Synthetic tests: `8fe7d32ccb7a2c6310e5681e44cb60ba80c6638a88f2e7716ddb884826f8bbce`
- JSON result: `caf8b5edd9e979e3ee07ff784173a358db944121e849ab1701e589d3933d9cb4`
- Raw per-history CSV: `b98bcab782a94de12616314ba634cae874f744916e71cf0d5610a88cecf271ec`
- Contrasts CSV: `924b51ee888068fb378789115fc651377e82efba97b5cffbe5fd3cdb59137cbf`

Synthetic tests: 2 passed. The JSON result retains hashes for each of the 832 source artifacts.
