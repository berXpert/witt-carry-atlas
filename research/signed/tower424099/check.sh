#!/bin/sh
set -eu
d=research/signed
a=$d/tower424099
gp=${1:-gp}
tmp=$(mktemp -d)
trap 'rm -f "$tmp/result" "$tmp/edge" "$tmp/direct" "$tmp/deep" "$tmp/layers"; rmdir "$tmp"' EXIT
sh "$d/degree30/check.sh" "$gp"
sh "$d/selmerdescent/check.sh" "$gp" "${2:-}"
sh "$d/sixtower/check.sh" "$gp" "${2:-}"
for name in upper points; do
    "$gp" -fq "$a/$name.gp" >"$tmp/result" 2>&1
    diff -u "$a/$name.txt" "$tmp/result"
done
awk 'NR>1{print $1}' "$a/upper.txt" >"$tmp/result"
awk '{print $1}' "$d/sixtower/candidates.txt" >"$tmp/edge"
diff -u "$tmp/edge" "$tmp/result"
python3 -B "$a/height.py" >"$tmp/result"
diff -u "$a/height.txt" "$tmp/result"
if [ "${2:-}" = --full ]; then
    c++ -O3 -std=c++17 -Wall -Wextra -Werror "$d/degree20/deep.cpp" -o "$tmp/deep"
    c++ -O3 -std=c++17 -Wall -Wextra -Werror "$d/degree20/direct.cpp" -o "$tmp/direct"
    export PYTHONPATH="$d/atlas"
    python3 -B "$d/degree20/edge.py" >"$tmp/edge"
    "$tmp/deep" 424099 <"$tmp/edge" >"$tmp/layers"
    python3 -B "$a/quotient.py" "$tmp/layers" "$tmp/direct" >"$tmp/result"
    diff -u "$a/quotient.txt" "$tmp/result"
fi
echo "Cubic 2-descent and rank-six witnesses on 424099 passed."
