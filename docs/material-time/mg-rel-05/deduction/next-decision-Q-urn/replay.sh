#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c SHA256SUMS
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
nice -n 10 python calculate.py "$temp" > "$temp/log.txt"
cmp moments.csv "$temp/moments.csv"
cmp phase-grid.csv "$temp/phase-grid.csv"
cmp summary.json "$temp/summary.json"
echo "Deterministic moment tables and independent verification reproduced"
