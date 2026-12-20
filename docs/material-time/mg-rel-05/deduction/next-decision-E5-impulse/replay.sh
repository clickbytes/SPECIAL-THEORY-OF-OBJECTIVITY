#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum --quiet -c SHA256SUMS
python study.py fit
python study.py report
nice -n 10 python audit.py --replay-subset
sha256sum --quiet -c SHA256SUMS
if [[ ${1:-} == full ]]; then
    scratch=$(mktemp -d)
    echo "Full replay scratch: $scratch"
    nice -n 10 python study.py train --out "$scratch"
    python study.py fit --out "$scratch"
    cp TRAINING.sha256 TRAIN-ROWS.sha256 "$scratch/"
    (cd "$scratch" && sha256sum --quiet -c TRAINING.sha256 && sha256sum --quiet -c TRAIN-ROWS.sha256)
    nice -n 10 python study.py holdout --out "$scratch"
    python study.py report --out "$scratch"
    nice -n 10 python audit.py --out "$scratch" --replay-subset
    cmp audit.json "$scratch/audit.json"
    cmp holdout-report.json "$scratch/holdout-report.json"
    sha256sum holdout/*.json > "$scratch/HOLDOUT-EXPECTED.sha256"
    (cd "$scratch" && sha256sum --quiet -c HOLDOUT-EXPECTED.sha256)
fi
