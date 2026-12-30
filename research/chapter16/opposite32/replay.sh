#!/usr/bin/env bash
# Full regeneration in a fresh temporary directory on macOS with Homebrew GMP.
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
root=$(dirname "$src")
out=$(mktemp -d)
echo "Scratch output $out"
cd "$out"
sed '/^void visit(Work/,$d' "$root/balanced28/scan.cpp" > core28.h
flags=(-O3 -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib -lgmpxx -lgmp)
clang++ "${flags[@]}" "$src/sample.cpp" -o sample
clang++ "${flags[@]}" -I"$root/balanced28" -I"$root/cuts31" -I. \
    "$src/scan.cpp" -framework Accelerate -o scan
for n in 9 10 11; do ./sample "$n"; done > sample.txt
diff -u "$src/sample.txt" sample.txt
for n in 3 4 5 6 7 8 9; do ./scan "$n" 0 "$((3**(n-1)))" > "$n.txt"; done
python3 -B "$src/run.py" > batches.log
for n in 3 4 5 6 7 8 9 10 11; do cmp "$src/$n.txt" "$n.txt"; done
echo "All triples agree."
