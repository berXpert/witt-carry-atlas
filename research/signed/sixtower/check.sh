#!/bin/sh
set -eu
gp=${1:-gp}
d=research/signed/sixtower
tmp=$(mktemp -d)
trap 'rm -f "$tmp/points" "$tmp/replay" "$tmp/direct" "$tmp/rows" "$tmp/layers" "$tmp/table" "$tmp/seven"; rmdir "$tmp"' EXIT
"$gp" -fq "$d/points.gp" > "$tmp/points" 2>&1
diff -u "$d/points.txt" "$tmp/points"
python3 -B "$d/check.py" > "$tmp/replay"
diff -u "$d/replay.txt" "$tmp/replay"
case ${2:-} in
    "") ;;
    --full)
        c++ -std=c++17 -O3 -Wall -Wextra -Werror "$d/../degree20/direct.cpp" -o "$tmp/direct"
        python3 -B "$d/check.py" "$tmp/direct" > "$tmp/rows"
        diff -u "$d/rows.txt" "$tmp/rows"
        c++ -std=c++17 -O3 -Wall -Wextra -Werror "$d/layers.cpp" -o "$tmp/layers"
        PYTHONPATH=research/signed/atlas python3 -B "$d/../degree20/edge.py" > "$tmp/table"
        "$tmp/layers" < "$tmp/table" > "$tmp/seven"
        diff -u "$d/layer7.txt" "$tmp/seven"
        ;;
    *) exit 1 ;;
esac
echo "Cubic points and signed tests on eight tower candidates passed."
