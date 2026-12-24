#!/bin/sh
# Both modes replay every layer, including 7 and 8 for E1858.
set -eu
gp=${1:-gp}
d=research/signed/deepzeros
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
tmp=$(mktemp -d)
trap 'rm -f "$tmp/rows" "$tmp/data"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 -Wall -Wextra -Werror "$d/rows.cpp" -o "$tmp/rows"
python3 -B "$d/check.py" "$tmp/rows" "$gp" > "$tmp/data"
diff -u "$d/replay.txt" "$tmp/data"
echo "E1745 and E1858 signed layer and rank witnesses passed."
