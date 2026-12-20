#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c EVIDENCE.sha256
sha256sum -c SOURCE.sha256
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
export MGREL_N01_OUTPUT="$scratch"
nice -n 10 python admissibility.py
nice -n 10 python regression.py
nice -n 10 python fronts.py
nice -n 10 python stratified.py
python -m pytest -q test_admissibility.py ../../runs/NEXT-96/hour1/C/reduction-audit/test_guard.py
python verify_replay.py "$scratch"
