#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
grep '  PROTOCOL.md$' FREEZE.sha256 | sha256sum --quiet -c -
sha256sum --quiet -c CORRECTION.sha256
sha256sum --quiet -c RATIONAL-FREEZE.sha256
sha256sum --quiet -c WITNESS-FREEZE.sha256
sha256sum --quiet -c SHA256SUMS
(cd ../next-decision-G-modes && sha256sum --quiet -c SHA256SUMS)
scratch=$(mktemp -d ../.G-pole-replay-XXXXXX)
trap 'rm -rf -- "$scratch"' EXIT
cp pole.py rational.py pole_witness.py "$scratch/"
nice -n 10 python "$scratch/pole.py"
nice -n 10 python "$scratch/rational.py"
nice -n 10 python "$scratch/pole_witness.py"
for name in brackets.csv summary.json rational.json pole-witness.json; do
    cmp "$name" "$scratch/$name"
done
echo 'G-pole archive replay verified'
