#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
echo "Scratch directory $tmp"
src=../../../../exploration
build() {
  c++ -std=c++17 -O3 -pthread -I"$src" "$1" $(pkg-config --cflags --libs gmp) -o "$2"
}
sed 's/z<=967/z<12/' ../orbit7/machine.cpp > "$tmp/sample.cpp"
build "$tmp/sample.cpp" "$tmp/sample"
c++ -std=c++17 -O3 ../orbit7/read.cpp -o "$tmp/read"
python3 -B -c 'import sys;sys.path.insert(0,"../orbit8");import src; from rows import silent;print(*silent(17),sep="\n")' > "$tmp/words"
cut -c1-11 "$tmp/words" | LC_ALL=C sort -u | "$tmp/sample" | "$tmp/read" "$tmp/words" > "$tmp/probes"
{ python3 -B linear.py "$tmp/probes"; python3 -B seed7054.py; } | diff -u expected.txt -
