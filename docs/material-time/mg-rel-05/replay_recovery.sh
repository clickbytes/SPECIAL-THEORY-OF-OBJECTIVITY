#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
python recovery01/experiment.py
python recovery01/analyze.py
python recovery01/check_engine.py
python recovery02/run.py
python recovery03/run_marginal.py
(cd recovery_review01 && python audit.py && python rec02_theory.py && python rec02_check.py)
(cd recovery03 && python independent.py)
python -m pytest -q recovery01 recovery02 recovery_review01 engine08
