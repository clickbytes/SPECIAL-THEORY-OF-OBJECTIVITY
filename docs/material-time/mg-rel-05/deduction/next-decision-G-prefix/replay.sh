#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
sha256sum --quiet -c FREEZE.sha256
sha256sum --quiet -c SHA256SUMS
(cd ../next-decision-G && sha256sum --quiet -c SHA256SUMS)
scratch=$(mktemp -d ../.G-prefix-replay-XXXXXX)
trap 'rm -rf -- "$scratch"' EXIT
cp prefix.py "$scratch/"
nice -n 10 python "$scratch/prefix.py"
for name in forecasts.csv summary.json; do
    cmp "$name" "$scratch/$name"
done
echo 'G-prefix archive replay verified'
