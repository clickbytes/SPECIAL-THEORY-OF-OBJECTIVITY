#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
here=$PWD
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$(git rev-parse --show-toplevel)"
m=docs/material-time/mg-rel-05
rev=345e9b038de208e4e1d1df067c4dd0f10b35b5f8
git -c core.packedGitWindowSize=16m -c core.packedGitLimit=256m archive "$rev" "$m/PILOT-RELEASE.json" "$m/tasks.jsonl" | tar -xC "$tmp"
python - "$tmp" "$m" >"$tmp/files" <<'PY'
from pathlib import Path
import json,sys
m=sys.argv[2]
p=Path(sys.argv[1])/m
manifest=json.loads((p/'PILOT-RELEASE.json').read_text())
for item in manifest['source_files']:
    print(item['path'])
for item in manifest['ledger_files'] + manifest['inputs']:
    print(m+'/'+item['path'])
for r in map(json.loads,(p/'tasks.jsonl').read_text().splitlines()):
    if 'E1' in r['experiments'] and r['kind']=='growth':
        print(m+'/data/'+r['id'][5:])
PY
mapfile -t files <"$tmp/files"
git -c core.packedGitWindowSize=16m -c core.packedGitLimit=256m archive "$rev" "${files[@]}" "$m/state" "$m/campaign.py" "$m/runner.py" "$m/diagnostics.py" "$m/scaling.py" "$m/mechanisms.py" "$m/pilot_review.py" | tar -xC "$tmp"
cd "$tmp/$m"
python pilot_review.py --data-root "$PWD/data" --release-manifest "$PWD/PILOT-RELEASE.json" \
 --revision a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766 \
 --output "$tmp/pilot.json" --bootstrap-replicates 10000
cmp "$tmp/pilot.json" "$here/pilot.json"
python "$here/check.py" "$PWD/data" "$tmp/pilot.json" >"$tmp/secondary.json"
cmp "$tmp/secondary.json" "$here/secondary.json"
if [[ ${1:-} == --power ]]; then
    python "$here/../next-decision-Q-empirical-power/empirical_power.py" --pilot-summary "$tmp/pilot.json" --design "$here/design.json" --output "$tmp/power.json"
    python - "$here/power.json" "$tmp/power.json" <<'PY'
import json,sys
def load(path):
    data=json.load(open(path))
    for row in data['results']:
        for key in ('seconds','process_peak_kib'):
            del row['continuous'][key]
    return data
assert load(sys.argv[1])==load(sys.argv[2])
PY
fi
