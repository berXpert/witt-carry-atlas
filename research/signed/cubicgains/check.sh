#!/bin/sh
set -eu
d=research/signed/cubicgains
gp=${1:-gp}
tmp=$(mktemp -d)
trap 'rm -f "$tmp/search" "$tmp/hits" "$tmp/check"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 -Wall -Wextra -Werror "$d/search.cpp" -o "$tmp/search"
"$tmp/search" > "$tmp/hits"
diff -u "$d/hits.txt" "$tmp/hits"
"$gp" -fq "$d/verify.gp" > "$tmp/check" 2>&1
diff -u "$d/replay.txt" "$tmp/check"
echo "E731, E1073 and E1178 cubic orbit checks passed."
