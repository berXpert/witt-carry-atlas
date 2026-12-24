#!/bin/sh
set -eu
gp=${1:-gp}
d=research/signed/degree20
tmp=$(mktemp -d)
trap 'rm -f "$tmp/rows" "$tmp/data" "$tmp/deep" "$tmp/edge" "$tmp/layers" "$tmp/expected"; rmdir "$tmp"' EXIT
"$gp" -fq -s 512M "$d/rank.gp" >"$tmp/data" 2>&1
c++ -O3 -std=c++17 -Wall -Wextra -Werror "$d/direct.cpp" -o "$tmp/rows"
case ${2:-} in
  "")
    python3 -B "$d/check.py" "$tmp/rows" >> "$tmp/data"
    head -12 "$d/replay.txt" >"$tmp/expected"
    ;;
  --full)
    c++ -O3 -std=c++17 -Wall -Wextra -Werror "$d/deep.cpp" -o "$tmp/deep"
    PYTHONPATH=research/signed/atlas python3 -B "$d/edge.py" >"$tmp/edge"
    "$tmp/deep" <"$tmp/edge" >"$tmp/layers"
    python3 -B "$d/check.py" "$tmp/rows" "$tmp/layers" >>"$tmp/data"
    cat "$d/replay.txt" >"$tmp/expected"
    ;;
  *) exit 1 ;;
esac
diff -u "$tmp/expected" "$tmp/data"
cat "$tmp/data"
