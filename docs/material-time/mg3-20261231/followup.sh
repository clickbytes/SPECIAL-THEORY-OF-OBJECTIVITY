#!/usr/bin/env bash
# Independent checks on the two-channel bounds and later controls.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
src=$PWD
out=$(mktemp -d)
echo "Supplement directory $out"
cp ./*.py "$out"
cd "$out"
for name in phase stability optimal fall mesh interlace gradient noise survival transfer; do python "$name.py" > "$name.json"; done
for name in tilt_replay phase_review stability_review stability_replay endpoint_review quartic correlation; do python "$name.py" > "$name.out"; done
python endpoint_review.py --pilot > endpoint_pilot.out
for f in *.json *.out; do
    if ! cmp -s "$src/$f" "$f"; then echo "inspect numerical differences in $f"; fi
done
