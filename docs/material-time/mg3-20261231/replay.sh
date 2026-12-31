#!/usr/bin/env bash
# Run from this directory. Generated files go to a fresh temporary directory.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
src=$PWD
out=$(mktemp -d)
echo "Replay directory $out"
cp ./*.py ./*.cpp "$out"
cd "$out"
cc=(g++ -O3 -std=c++17 -Wall -Wextra -fsanitize=signed-integer-overflow -fno-sanitize-recover=all)
"${cc[@]}" cells.cpp -o cells
"${cc[@]}" collision.cpp -o collision
g++ -O3 -std=c++20 forest_replay.cpp -o forest
./forest > forest_replay.out
for n in 3 6 9 12 15; do ./cells "$n"; done > cells.txt
for n in 3 6 9 12 15 18; do ./collision "$n"; done > collision.txt
for f in forest_replay.out cells.txt collision.txt; do diff -u "$src/$f" "$f"; done
if [[ ${1:-quick} == full ]]; then
    ./cells 18 > extra.txt
    ./collision 21 > n21.txt
    diff -u "$src/extra.txt" extra.txt
    diff -u "$src/n21.txt" n21.txt
else
    cp "$src/extra.txt" "$src/n21.txt" .
fi
python check_cells.py > direct.txt
for name in orbit springs mixed doublets phase stability; do python "$name.py" > "$name.json"; done
for name in rare classes n21check; do python "$name.py" > "$name.txt"; done
for name in bands_replay low_replay tuned_replay tensor_review crossings mixed_replay doublet_replay reflection_replay stretch_replay; do python "$name.py" > "$name.out"; done
for f in rare.txt classes.txt n21check.txt; do diff -u "$src/$f" "$f"; done
if [[ ${1:-quick} == full ]]; then
    python walk.py > walk.jsonl
    python plane.py 12 24 48 96 192 > plane.jsonl
    python plane.py 384 > large.jsonl
    for n in 12 24 48 96 192; do python bloch.py "$n" > "wave-$n.jsonl"; done
else
    cp "$src"/*.jsonl .
fi
python reduce_walk.py > walk.txt
python reduce_plane.py > plane.txt 2>&1
python reduce_wave.py 12 24 48 96 192 > wave.txt
echo "Check floating point summaries against $src, allowing for platform differences"
head -c 300 mixed.json
echo
cat plane.txt wave.txt
