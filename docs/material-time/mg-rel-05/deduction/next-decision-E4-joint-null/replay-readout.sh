#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
sha256sum --quiet -c READOUT-FREEZE.sha256
sha256sum --quiet -c FULL-READOUT.sha256
native=$(realpath "$1")
receipt="$native/window-evidence/pilot-1797806814149798629.json"
scratch=$(mktemp -d)
nice -n 10 python readout.py --root "$native" --receipt "$receipt" --receipt-sha f1a09bedf883f5f1a236264628e32cdb3305d1b2acf191c32ba49f59516848d0 --archive-commit 4840b5f60063bc17fd8957a5b13fd23f6beafed9 --out "$scratch"
gzip -n "$scratch"/rows.csv
for file in rows.csv.gz moments-readout.csv intervals.csv readout.json; do
    cmp "full-readout/$file" "$scratch/$file"
done
python plot_readout.py "$scratch"
rm "$scratch"/phase-map.png "$scratch"/phase-map.svg "$scratch"/rows.csv.gz "$scratch"/moments-readout.csv "$scratch"/intervals.csv "$scratch"/readout.json
rmdir "$scratch"
echo 'Closed E4 full readout replay verified'
