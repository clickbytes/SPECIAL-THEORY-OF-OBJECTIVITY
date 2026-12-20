#!/usr/bin/env bash
# Run only on a temporary copy. No worker, scheduler or held-out files are read.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
cd "$(dirname "$0")"
sha256sum --quiet -c INPUTS.sha256
for folder in composition feedback grammar transport; do (cd "$folder" && sha256sum --quiet -c SHA256SUMS); done
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
base="$tmp/material-time/mg-rel-05/deduction"
mkdir -p "$base"
cp -r composition feedback grammar transport "$base/"
while read -r hash file; do
  mkdir -p "$base/$(dirname "$file")"
  cp "$file" "$base/$file"
done < INPUTS.sha256
cd "$base"
export MPLCONFIGDIR="$tmp/mpl"
(cd grammar && python verify.py > results.json && sha256sum --quiet -c SHA256SUMS)
(cd composition && python decompose.py && python envelope.py > envelope.csv && sha256sum --quiet -c SHA256SUMS)
(cd feedback && python feedback.py && sha256sum --quiet -c SHA256SUMS)
(cd transport && python bridges.py && python laws.py && python cumulative.py && python certificate.py && python figure.py && sha256sum --quiet -c SHA256SUMS)
python -m pytest -q .
