#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c SUPPLEMENT-EVIDENCE.sha256
nice -n 10 python -m pytest -q test_supplement.py
if [[ $# -eq 0 ]]; then
    exit 0
fi
if [[ $# -ne 4 || "$1" != "--native-root" || "$3" != "--workspace" ]]; then
    echo "Expected --native-root PATH --workspace PATH" >&2
    exit 2
fi
native="$2"
workspace="$4"
probe='probe:f50-h201-r0-q05000-a02500-b02500-TD-candidate:g3:10'
nice -n 10 python supplement.py plan --native-root "$native" --workspace "$workspace" --probe-id "$probe" --seed 20261220
nice -n 10 python supplement.py validate --workspace "$workspace"
nice -n 10 python supplement.py run --workspace "$workspace"
nice -n 10 python supplement.py audit --workspace "$workspace"
nice -n 10 python supplement.py resume --workspace "$workspace"
python verify-dryrun.py "$workspace"
