# Archived selection development replay

All three archived-only selection development artifacts reproduced byte-for-byte in the current software environment, using the fixed 16 known roots and no active continuation outcomes:

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
nice -n 10 python development.py --length-only | cmp - development.json
nice -n 10 python development.py | cmp - development-degree.json
nice -n 10 python development_multi.py | cmp - development-multi.json
```

All active study evidence and supplemental replay manifests were independently checked again after the g6 checkpoint. The four-cohort mismatch retrospective also reproduced byte-for-byte. This additional receipt leaves frozen manifests unchanged.
