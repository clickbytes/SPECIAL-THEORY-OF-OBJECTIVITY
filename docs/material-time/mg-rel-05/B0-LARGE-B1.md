# B0 larger transfer on training grammar B, root D

Extension of the [small paired benchmark](B0-TRANSFER-839.md) using the
same scratch namespace, seed stream and configuration. One process per
method, fast followed by reference, one trial each on a shared host.
No production tasks or held-out data were used.

| Graph | Frozen seconds | Fast seconds | Ratio | Fast gap |
|---|---:|---:|---:|---:|
| g5 base | 8.389 | 2.546 | 3.30× | 2.00138e-5 |
| g5 rewired 10% | 8.695 | 2.209 | 3.94× | 1.98864e-5 |
| g6 base | 113.663 | 8.043 | 14.13× | 2.16235e-6 |
| g6 rewired 10% | 89.788 | 6.224 | 14.43× | 2.19137e-6 |

The [reference](b0-large-B1-reference.json) E6 relaxation failed in all
four larger cases. Both shifts of the [experimental run](b0-large-B1-fast.json)
passed their null and residual checks. The [comparison](b0-large-B1-audit.json)
matched all eight g3–g6 graph hashes and reported non-gap digests, including
four matches against the archived g3/g4 inputs. Perturbed metadata transfer
and event dynamics retain their blocked statuses. Peak RSS rose from
171,340 to 192,760 KiB. Scratch file sizes rose from 4,564,737 to
4,568,710 bytes. These ratios include time spent in failed searches.
Two shifts share one solver. No independent large-graph truth, throughput
forecast or new release follows. Multiworker memory remains untested.

Reproduce from MG5 in Bash, keeping the archived raw records unchanged.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
out=$(mktemp -d)
for mode in fast reference
do
  python b0_transfer.py B 1 "$mode" 0 6 > "$out/b0-large-B1-$mode.json"
done
python b0_large_audit.py "$out"
```
