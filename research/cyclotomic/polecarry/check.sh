#!/bin/sh
# Reproduce the three parallel checks and the corrected pole symbols.
set -eu
gp=${1:-gp}
py=${FLINT_PYTHON:-python3}
c=research/cyclotomic
tmp=$(mktemp -d)
trap 'rm -f "$tmp/product" "$tmp/paired" "$tmp"/*.txt; rmdir "$tmp"' EXIT
"${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -Werror -pthread "$c/density/paired.cpp" -o "$tmp/paired"
"${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -Werror "$c/inert/product.cpp" -o "$tmp/product"
"$py" -B "$c/density/verify.py" "$gp" "$tmp/paired" > "$tmp/paired.txt"
diff -u "$c/density/replay.txt" "$tmp/paired.txt"
tail -2 "$tmp/paired.txt"
"$py" -B "$c/complement/replay.py" "$gp" "$tmp/product" > "$tmp/complement.txt"
diff -u "$c/complement/replay.txt" "$tmp/complement.txt"
tail -2 "$tmp/complement.txt"
"$py" -B "$c/polecarry/test.py" "$gp" > "$tmp/transport.txt"
diff -u "$c/polecarry/replay.txt" "$tmp/transport.txt"
tail -2 "$tmp/transport.txt"
sh "$c/densityformal/check.sh"
