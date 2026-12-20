#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum --quiet -c EVIDENCE.sha256
nice -n 15 python seal.py | cmp - seal.json
nice -n 15 python synthetic.py | cmp - synthetic.json
nice -n 15 python -m pytest -q test_stats.py
nice -n 15 python stats.py sealed-score
nice -n 15 python graphs.py sealed-score
nice -n 15 python sensitivity.py
sha256sum --quiet -c EVIDENCE.sha256
