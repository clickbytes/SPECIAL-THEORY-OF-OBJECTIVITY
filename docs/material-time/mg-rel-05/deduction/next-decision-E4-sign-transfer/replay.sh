#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
grep -E '  (PROTOCOL.md|mask.cpp)$' FREEZE.sha256 | sha256sum --quiet -c -
sha256sum --quiet -c CORRECTION.sha256
sha256sum --quiet -c G6-EVIDENCE.sha256
sha256sum --quiet -c SHA256SUMS
scratch=$(mktemp -d)
nice -n 10 python experiment.py g6 --out "$scratch"
python experiment.py report --out "$scratch"
nice -n 10 python experiment.py g7 --out "$scratch"
python experiment.py report --out "$scratch"
python audit.py --out "$scratch"
for file in g6-index.json g7-index.json report-g6.json report.json audit.json g6/*.json g7/*.json; do
    cmp "$file" "$scratch/$file"
done
rm "$scratch"/g6/*.json "$scratch"/g7/*.json "$scratch"/g6-index.json "$scratch"/g7-index.json "$scratch"/report-g6.json "$scratch"/report.json "$scratch"/audit.json
rmdir "$scratch"/g6 "$scratch"/g7 "$scratch"
echo 'Independent targeted sign replay verified'
