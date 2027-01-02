#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp ./*.py seeds.json conv.cpp "$tmp/"
cd "$tmp"
export OPENBLAS_NUM_THREADS=1
g++ -std=c++17 -O3 -march=native -fopenmp -shared -fPIC conv.cpp -o conv.so
python3 field.py
python3 lean-controls.py
python3 test.py
if [ "${1:-}" = seeds ]; then
 python3 seeds.py > regenerated.json
 cmp seeds.json regenerated.json
fi
for p in 4000 4200; do python3 real.py "$p"; done
python3 direct.py 4000 4200
python3 moments.py 4000 4200
