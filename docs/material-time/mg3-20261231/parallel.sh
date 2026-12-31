#!/usr/bin/env bash
# Full replay on a machine with five available CPU cores. Run in the source directory.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
src=$PWD
out=$(mktemp -d)
echo "Replay directory $out"
cp ./*.py ./*.cpp "$out"
cd "$out"
run() {
    local group=$1
    case "$group" in
      count)
        g++ -std=c++17 -O3 -Wall -fsanitize=signed-integer-overflow -fno-sanitize-recover=all cells.cpp -o cells
        for n in 3 6 9 12 15; do ./cells "$n"; done > cells.txt
        ./cells 18 > extra.txt
        for f in cells.txt extra.txt; do diff -u "$src/$f" "$f"; done
        python check_cells.py > direct.txt ;;
      audit)
        g++ -std=c++17 -O3 -Wall collision.cpp -o collision
        for n in 3 6 9 12 15 18; do ./collision "$n"; done > collision.txt
        ./collision 21 > n21.txt
        for f in collision.txt n21.txt; do diff -u "$src/$f" "$f"; done
        python n21check.py > n21check.txt ;;
      motion)
        for n in 12 24 48 96 192; do python bloch.py "$n" > "wave-$n.jsonl"; done
        python reduce_wave.py 12 24 48 96 192 > wave.txt ;;
      static)
        python plane.py 12 24 48 96 192 > plane.jsonl
        python plane.py 384 > large.jsonl
        python reduce_plane.py > plane.txt 2>&1
        python walk.py > walk.jsonl
        python reduce_walk.py > walk.txt ;;
      local)
        for name in orbit phase stability mixed doublets springs; do python "$name.py" > "$name.json"; done
        for name in bands_replay low_replay tuned_replay tensor_review crossings mixed_replay doublet_replay reflection_replay stretch_replay; do python "$name.py" > "$name.out"; done
        g++ -std=c++20 -O3 forest_replay.cpp -o forest
        ./forest > forest_replay.out
        diff -u "$src/forest_replay.out" forest_replay.out ;;
    esac
    echo "$group passed"
}
pids=()
for group in count audit motion static local; do run "$group" > "$group.log" 2>&1 & pids+=("$!"); done
rc=0
for p in "${pids[@]}"; do wait "$p" || rc=1; done
cat *.log
if ((rc)); then exit 1; fi
python rare.py > rare.txt
python classes.py > classes.txt
for f in rare.txt classes.txt; do diff -u "$src/$f" "$f"; done
for f in *.json *.jsonl *.out *.txt; do
    if ! cmp -s "$src/$f" "$f"; then echo "inspect numerical differences in $f"; fi
done
