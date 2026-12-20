#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum --quiet -c EVIDENCE.sha256
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
run_check() {
    local target=$1
    shift
    echo "Checking $target"
    nice -n 15 python "$@" > "$tmp/$target"
    nice -n 15 python - "$target" "$tmp/$target" <<'PY'
import json
import sys
def science(d):
    if isinstance(d,dict):
        ignore={'max_hwm_kib','compile_three_reducers_s','compile_two_reducers_s',
                'seconds','wall_s','medians','provisional_seconds'}
        return {k:science(v) for k,v in d.items() if k not in ignore}
    if isinstance(d,list):
        return [science(x) for x in d]
    return d
with open(sys.argv[1]) as old,open(sys.argv[2]) as new:
    if science(json.load(old))!=science(json.load(new)):
        raise ValueError('Different numerical results for '+sys.argv[1])
PY
}
nice -n 15 python -m pytest -q test_guard.py
run_check small.json small.py
run_check v2-small.json -c 'from guard import GuardedReducer; from small import main; main(GuardedReducer)'
run_check v3-small.json -c 'from pivot import BlockReducer; from small import main; main(BlockReducer)'
run_check stress.json stress.py
run_check v3-stress.json block_stress.py
run_check large.json large.py
run_check v2-large.json validate_large.py
run_check v3-large.json -c 'from pivot import BlockReducer; from validate_large import main; main(BlockReducer)'
run_check assisted-v2.json assisted_v2.py
run_check paired.json paired.py
echo 'Reduction audit complete'
