#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=../../../../exploration
build() {
  c++ -std=c++17 -O3 -pthread -I"$src" "$1" $(pkg-config --cflags --libs gmp) -o "$2"
}
build ../orbit6/rows.cpp "$tmp/parents"
"$tmp/parents" > "$tmp/data"
# Two batches of six initial zero counts cover the D7 signature set.
sed 's/z<=967/z<12/' ../orbit7/machine.cpp > "$tmp/sample.cpp"
build "$tmp/sample.cpp" "$tmp/sample"
c++ -std=c++17 -O3 ../orbit7/read.cpp -o "$tmp/read"
python3 -B -c 'import src; from rows import silent;print(*silent(17),sep="\n")' > "$tmp/words"
cut -c1-11 "$tmp/words" | LC_ALL=C sort -u | "$tmp/sample" | "$tmp/read" "$tmp/words" > "$tmp/probes"
{
    python3 -B memory.py "$tmp/data"
    python3 -B costs.py "$tmp/data"
    python3 -B slots.py "$tmp/probes"
} | diff -u expected.txt -
echo 'D8 parent memory, child costs and slot minima passed'
