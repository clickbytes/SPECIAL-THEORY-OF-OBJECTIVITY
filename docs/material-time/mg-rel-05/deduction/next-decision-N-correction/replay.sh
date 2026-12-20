#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c EVIDENCE.sha256
sha256sum -c SOURCE.sha256
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
nice -n 10 python check.py "$scratch/controls.json"
python -m pytest -q test_corrected.py
python - "$scratch" <<'PY'
import json
from pathlib import Path
import math
import sys
a=json.loads(Path("controls.json").read_text())
b=json.loads((Path(sys.argv[1])/"controls.json").read_text())
from verify import compare
compare(a,b)
print("Exact controls reproduced")
PY
if [[ "${1:-}" == "--benchmark" ]]; then
    nice -n 10 python benchmark.py "$scratch/benchmark.json"
    python verify.py "$scratch/benchmark.json"
fi
