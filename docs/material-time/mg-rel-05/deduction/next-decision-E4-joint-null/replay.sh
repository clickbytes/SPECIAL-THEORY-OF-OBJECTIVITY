#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
sha256sum --quiet -c FREEZE.sha256
sha256sum --quiet -c SHA256SUMS
scratch=$(mktemp -d)
g++ -O3 -std=c++17 joint_null.cpp -o "$scratch"/joint-null
nice -n 10 "$scratch"/joint-null pairs.csv "$scratch"/moments.csv "$scratch"/groups.csv
python calibrate.py "$scratch"
for name in moments.csv groups.csv calibration.json; do
    cmp "$name" "$scratch/$name"
done
rm "$scratch"/joint-null "$scratch"/moments.csv "$scratch"/groups.csv "$scratch"/calibration.json
rmdir "$scratch"
echo 'Joint E4 calibration replay verified'
