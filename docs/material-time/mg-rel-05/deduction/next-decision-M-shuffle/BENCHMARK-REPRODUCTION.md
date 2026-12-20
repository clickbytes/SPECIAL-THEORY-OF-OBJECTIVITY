# Known-history resource benchmark reproduction

The frozen protocol used timing observations in benchmark.json and benchmark-g7.json from known family50 h201 T-root candidate, before fresh sampling. The latter was executed as an inline command; benchmark_g7.py preserves its exact logic for reproduction. Both scripts measure current wall time and maximum RSS, which will vary by host/load. Scientific F64 values and rank status should reproduce. Native growth benchmark checks through g4 were exact.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
nice -n 10 python benchmark.py
nice -n 10 python benchmark_g7.py
```
