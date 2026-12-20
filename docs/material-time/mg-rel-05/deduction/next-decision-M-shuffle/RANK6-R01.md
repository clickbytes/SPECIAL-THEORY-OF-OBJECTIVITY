# Rank6 execution correction R01

The first command stopped before any rank calculation or output because importing module audit after the legacy MG4 imports resolved the existing MG4 audit module. The [failed log](rank6-import-failure.log) is preserved. The unchanged original source and [frozen scope](RANK6.md) remain available. The corrected rank6_fixed.py resolves the intended sibling independent audit via an explicit unique module name. Only import resolution and the new receipt manifest name change. All chronological first4 histories, rank solver, graph checks, metrics and interpretation remain unchanged. No rank outcome was seen.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c RANK6-R01.sha256
nice -n 10 python rank6_fixed.py --output rank6
```
