#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
sha256sum --quiet -c SOURCE.sha256
sha256sum --quiet -c FREEZE.sha256
sha256sum --quiet -c PREDICTIONS.sha256
sha256sum --quiet -c SHA256SUMS
scratch=$(mktemp -d ../.G-fresh-replay-XXXXXX)
trap 'rm -rf -- "$scratch"' EXIT
nice -n 10 python fresh.py prepare --out "$scratch"
cmp prediction-index.json "$scratch/prediction-index.json"
for file in predictions/*.json; do
    cmp "$file" "$scratch/$file"
done
cp PREDICTIONS.sha256 "$scratch/"
nice -n 10 python fresh.py targets --out "$scratch"
python fresh.py report --out "$scratch"
python verify_replay.py "$scratch"
nice -n 10 python audit.py --out "$scratch"
cmp graph-audit.json "$scratch/graph-audit.json"
echo 'G-fresh chronological replay verified'
