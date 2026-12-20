#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum --quiet -c SHA256SUMS
sha256sum --quiet -c SOURCE.sha256
python test_design.py
nice -n 10 python audit.py
python rare.py report
sha256sum --quiet -c SHA256SUMS
sha256sum --quiet -c SOURCE.sha256
if [[ ${1:-} == full ]]; then
    scratch=$(mktemp -d)
    echo "Full replay scratch: $scratch"
    nice -n 10 python rare.py prepare --out "$scratch"
    cp PREDICTIONS.sha256 "$scratch/"
    (cd "$scratch" && sha256sum --quiet -c PREDICTIONS.sha256)
    nice -n 10 python rare.py targets --out "$scratch"
    python rare.py report --out "$scratch"
    nice -n 10 python audit.py --out "$scratch"
    cmp report.json "$scratch/report.json"
    cmp audit.json "$scratch/audit.json"
    sha256sum targets/*.json > "$scratch/TARGETS-EXPECTED.sha256"
    (cd "$scratch" && sha256sum --quiet -c TARGETS-EXPECTED.sha256)
fi
