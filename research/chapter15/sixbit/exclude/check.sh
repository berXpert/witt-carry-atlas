#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp rows.py "$tmp/"
(cd "$tmp" && python3 rows.py)
python3 - "$tmp/rows.txt" <<'PY'
import sys
assert [int(r,16) for r in open(sys.argv[1])]==[int(r.strip()[::-1],2) for r in open('../matrix.txt')]
PY
for name in eight independent; do
  g++ -std=c++17 -O3 -march=native -fopenmp "$name.cpp" -o "$tmp/$name"
  "$tmp/$name" < "$tmp/rows.txt" > "$tmp/out"
  sort "$tmp/out" > "$tmp/sorted"
  sort "$name.log" > "$tmp/ref"
  cmp "$tmp/sorted" "$tmp/ref"
done
