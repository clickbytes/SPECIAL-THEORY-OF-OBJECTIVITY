#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
sha256sum --quiet -c FREEZE.sha256
sha256sum --quiet -c SHA256SUMS
(cd ../next-decision-G-fresh && sha256sum --quiet -c SHA256SUMS)
(cd ../next-decision-G-pole && sha256sum --quiet -c SHA256SUMS)
scratch=$(mktemp -d ../.G-cost-replay-XXXXXX)
trap 'rm -rf -- "$scratch"' EXIT
cp benchmark.py "$scratch/"
nice -n 10 python "$scratch/benchmark.py"
python verify_replay.py "$scratch/benchmark.json"
