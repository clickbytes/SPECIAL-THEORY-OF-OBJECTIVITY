#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c CANDIDATE-RUN-EVIDENCE.sha256
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
nice -n 10 python candidate_readout.py --archive candidate-run-evidence/archive --output "$scratch"
for path in candidate-run-evidence/readout/*; do
    cmp "$path" "$scratch/$(basename "$path")"
done
