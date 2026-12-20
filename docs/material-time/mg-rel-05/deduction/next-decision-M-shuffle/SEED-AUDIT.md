# Independent all-history seed and ordered graph checksum reconstruction

A separate adjacency-tag implementation regenerates every stochastic source bit sequence from the frozen physical slot, paired branch, neighbor and acceptance streams. It does not import the source fast-growth function. Independent chronological/age grouping and permutations reproduce every matched sequence from its original random words. Direct ordered slot replay reconstructs all source/control graph and tag hashes, active and cumulative D counts at every checkpoint.

| Cohort | Histories | Exact sequences | Exact checkpoint fields |
|---|---:|---:|---:|
| Pilot | 8 | 144 | 2,304 |
| Independent validation g6 | 32 | 576 | 9,216 |
| Nested g7 first8 | 8 | 144 | 2,880 |

All checks passed. The nested g7 records duplicate the first eight g6 prefixes; these counts describe verification workload, not new independent histories. The separate native bridge/projector audits verify scientific numerical measurements on selected histories. No full duplicate all-g7 metric batch was run.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
python seed_audit.py --folder pilot --family 0x4d334191 | cmp - pilot-seed-audit.json
python seed_audit.py --folder validation --family 0x4d334192 | cmp - validation-seed-audit.json
python seed_audit.py --folder validation-g7 --family 0x4d334192 | cmp - g7-seed-audit.json
sha256sum -c SEED-AUDIT.sha256
```
