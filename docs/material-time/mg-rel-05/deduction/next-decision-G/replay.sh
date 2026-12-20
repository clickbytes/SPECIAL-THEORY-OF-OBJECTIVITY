#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
sha256sum --quiet -c FREEZE.sha256
sha256sum --quiet -c SHA256SUMS
scratch=$(mktemp -d ../.G-replay-XXXXXX)
trap 'rm -rf -- "$scratch"' EXIT
cp replay.py audit.py "$scratch/"
nice -n 10 python "$scratch/replay.py"
nice -n 10 python "$scratch/audit.py"
# Normalize only record terminators for the repository whitespace policy.
sed -i 's/\r$//' "$scratch/forecasts.csv"
for name in forecasts.csv summary.json audit.json; do
    cmp "$name" "$scratch/$name"
done
echo 'G archive replay verified'
