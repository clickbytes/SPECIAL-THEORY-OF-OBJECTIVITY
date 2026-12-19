#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c SOURCE-MANIFEST.sha256
python successor.py --stage breadth --status
python depth_prefix.py plan --scope joint-focus
python depth.py --status
python depth_audit.py
python depth_comparison.py
