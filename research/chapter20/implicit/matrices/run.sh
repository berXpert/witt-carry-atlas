#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cxx=${CXX:-c++}
gmp=()
if [ -f /opt/homebrew/include/gmpxx.h ]; then
  gmp=(-isystem /opt/homebrew/include -L/opt/homebrew/lib)
fi
"$cxx" -std=c++17 -O3 "${gmp[@]}" ../../replay/census.cpp -lgmpxx -lgmp -o "$tmp/census"
"$cxx" -std=c++17 -O3 bench.cpp -o "$tmp/bench"
for m in 4 5 6; do
  "$tmp/census" 1 "$m" > "$tmp/input"
  "$tmp/bench" "$m" ../../data/81.csv < "$tmp/input"
done
