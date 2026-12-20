# E1 state-gated partial readout — checkpoint 839

**Scope:** partial descriptive checkpoint only. No power result, confirmatory verdict, or pooled-binomial inference is reported.

## State and release coverage

The readout was produced by `pilot_review.py` with the absolute data root and frozen `PILOT-RELEASE.json`. Release validation covered all 832 E1 tasks: 80 growth and 752 depth. Campaign state reported 289 COMPUTED / 543 PENDING total: all 80 growth tasks COMPUTED; 209 depth COMPUTED / 543 PENDING. No blocked/corrupt states were reported in this checkpoint.

Per-history task status:

| History | Computed | Pending | Status |
| ---: | ---: | ---: | --- |
| 201 | 104 | 0 | Full E1 growth/depth block |
| 202 | 104 | 0 | Full E1 growth/depth block |
| 203 | 31 | 73 | Partial; remaining cells pending |
| 204–208 | 10 each | 94 each | Growth complete; depth pending |

Each history has 10 growth + 94 depth task slots. The state-gated reader opened native growth/cheap outputs only for tasks whose frozen state was COMPUTED. Pending rows remain missing in every denominator.

## G1 exact binomial lower bounds

The G1 denominator is eight histories for each of the four branches and two roots. Only PASS contributes a success; PENDING remains in the fixed denominator as failure/missing. The reported lower bound is the one-sided exact 95% Clopper–Pearson bound, `Beta.ppf(0.05, k, n-k+1)`. It is marginal per branch/root; no pooled 64-cell binomial is formed.

| Branch | Root 0 | Root 1 |
| --- | --- | --- |
| candidate | 2/8; 6 pending; lower bound 0.0463893 | 2/8; 6 pending; lower bound 0.0463893 |
| balanced | 2/8; 6 pending; lower bound 0.0463893 | 2/8; 6 pending; lower bound 0.0463893 |
| identity | 2/8; 6 pending; lower bound 0.0463893 | 2/8; 6 pending; lower bound 0.0463893 |
| shuffle | 2/8; 6 pending; lower bound 0.0463893 | 2/8; 6 pending; lower bound 0.0463893 |

For all eight arms, histories 201 and 202 are PASS; histories 203–208 are PENDING. The partial h203 block contributes no G1 pass because its required inputs are not complete. These counts do not assert an all-arm gate result; they remain partial.

## Reproduction and hashes

```bash
python docs/material-time/mg-rel-05/pilot_review.py \
  --data-root /home/ppotepa/git/labs/physics/STO-MGREL05-worktree/docs/material-time/mg-rel-05/data \
  --release-manifest /home/ppotepa/git/labs/physics/STO-MGREL05-worktree/docs/material-time/mg-rel-05/PILOT-RELEASE.json \
  --output /home/ppotepa/git/labs/physics/STO-MGREL05-worktree/docs/material-time/mg-rel-05/e1-growth-readout/e1-growth-readout-partial-checkpoint-839.json \
  --bootstrap-replicates 10000
```

- Frozen release code revision: `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`
- Readout JSON SHA-256: `42ac34fb4c8ee53d5efc1ac4288e4753dd52bf11c640f3653d5752325db33b5d`
- Reader source SHA-256: `bec70c21ce270126c0b0aa3889da629c3b1ec043d9eac246425657dbb75df6dc`

The JSON retains the full fixed eight-history denominators and continuous contrasts. Bootstrap intervals, where available, are descriptive whole-history summaries; no power calculation or confirmation was performed.
