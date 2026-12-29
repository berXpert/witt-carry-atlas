#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rows=${1:-$tmp/rows}
if [[ $# == 0 ]]; then
    python3 -B k6/rows.py "$rows" | diff -u k6/rows.txt -
fi
sed 's/int,12/int,14/;s/j==11/j==13/' k9/silent.cpp > "$tmp/silent.cpp"
sed 's/531441/1594323/g;s/33052/112780/g' k12/boundary.py > "$tmp/boundary27.py"
sed '/^int main/,$d' k6/stops.cpp > "$tmp/pair.hpp"
c++ -O3 -std=c++17 "$tmp/silent.cpp" -o "$tmp/silent"
c++ -O3 -std=c++17 -I"$tmp" k13/eval.cpp -o "$tmp/eval"
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
"$tmp/silent" > "$tmp/T"
PYTHONPATH=k12 python3 -B "$tmp/boundary27.py" "$rows" "$tmp/T" "$tmp/a" > "$tmp/results"
python3 -B k12/layer.py "$rows" "$tmp/a" "$tmp/b" >> "$tmp/results"
python3 -B k13/profile.py "$rows" "$tmp/a" >> "$tmp/results"
python3 -B k13/residual.py "$rows" "$tmp/b" "$tmp/eval" "$tmp/ghost" "$tmp/c" >> "$tmp/results"
python3 -B k13/assemble27.py "$rows" "$tmp/c" "$tmp/table" "$tmp/pre" >> "$tmp/results"
cmp "$tmp/table" k13/table.json
python3 -B k13/check.py "$rows" "$tmp/c" >> "$tmp/results"
diff -u k13/results.txt "$tmp/results"
c++ -O3 -std=c++17 k12/flags.cpp -o "$tmp/search"
python3 -B k13/flags.py "$tmp/pre" "$tmp/search" | diff -u k13/flags.out.txt -
echo 'K13 verified'
