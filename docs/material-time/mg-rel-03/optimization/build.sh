#!/bin/sh
set -eu
cd "$(dirname "$0")"
gcc -O3 -march=native -ffp-contract=off -shared -fPIC fused.c -lm -o fused.so
