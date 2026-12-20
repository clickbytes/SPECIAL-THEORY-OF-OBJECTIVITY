#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c SHA256SUMS
python -m pytest -q test_empirical_power.py
temp=$(mktemp)
trap 'rm -f "$temp"' EXIT
nice -n 10 python empirical_power.py --synthetic synthetic.json --design synthetic-design.json --output "$temp"
python - "$temp" <<'PY'
import json,sys
def normalized(path):
    result=json.load(open(path))
    for row in result['results']:
        for key in ('seconds','process_peak_kib'):
            row['continuous'].pop(key)
    return result
assert normalized(sys.argv[1])==normalized('synthetic-result.json')
print('Synthetic numerical evidence reproduced; resource receipts are machine-dependent.')
PY
