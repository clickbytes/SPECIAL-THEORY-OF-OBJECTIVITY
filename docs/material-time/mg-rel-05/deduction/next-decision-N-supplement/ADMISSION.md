# Narrow supplemental E7 candidate admission receipt

20 December 2026. **Eight tasks qualified for a candidate plan, all
remain PENDING.** The protocol [ADMISSION-PROTOCOL](ADMISSION-PROTOCOL.md)
was committed before generating any supplemental source IDs.
No candidate observation or native production job was run.

All eight previously fixed production-size benchmark fixtures passed.
The independently verified source hashes and native states match the
benchmark inputs. The separate supplement's manifest and task list are
archived in [admission-evidence](admission-evidence), together with
the complete collision and source-pair check. Candidate manifest SHA256
`571cca73f8d1e24d64a06bb01329c704bd44493a8a68cd1cf0deb770947ff679`.

| Control | Result |
|---|---:|
| Candidate tasks | 8 |
| Distinct stable IDs | 8 |
| Native ledger IDs checked | 17,680 |
| Collision with native IDs | 0 |
| Collision with prior g3/10 supplement | 0 |
| Baseline-paired source groups | 4 |
| Held pairs | 0 |
| Candidate results computed | 0 |

All IDs are family50 h201, TD/candidate, both roots, g6/g7, base/10.
Supplement seed 20261221 differs from prior g3/10 development seed
20261220. Each paired group shares its baseline source IDs and
seed words across both graph tags. The new uniform vertex draws are
27,854 and 22,674 for root0 g6/g7, and 15,188 and 210,636 for root1
g6/g7. Central/peripheral choices are separately recorded. This is
a controlled engineering intake on already benchmarked development
snapshots, without new statistical histories or a native release.

The candidate manifest is an immutable evidence copy and must not be
used as a writable workspace inside the source lab. To recreate it
for reviewed isolated execution, from here run:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c ADMISSION-EVIDENCE.sha256
nice -n 10 python admission.py --native-root /path/to/verified/native/mg-rel-05 --workspace /disk/path/new-candidate --output /disk/path/new-admission-receipt
```

The exact IDs and source identities must match the archived ledger,
independently of workspace location. After coordinator review only,
use the standalone supplement's validate, run, audit and resume
commands against that new workspace. The native job paths and existing
E5/E6/E7 observations remain static. The candidate is narrow; broader
family50 source coverage, other grammars/schedules/initial graphs and
independent scientific source transfer still require separate review.
