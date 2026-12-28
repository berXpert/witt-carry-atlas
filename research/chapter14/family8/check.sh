#!/bin/sh
set -eu
gp=${1:-gp}
d=research/chapter14/family8
out=$(mktemp -d)
trap 'rm -f "$out"/*; rmdir "$out"' EXIT
python3 -B "$d/certificates/audit.py" > "$out/audit"
diff -u "$d/certificates/results.txt" "$out/audit"
tail -1 "$out/audit"
sh research/signed/retention/check.sh "$gp"
"$gp" -fq -s 512M < "$d/extra.gp" > "$out/extra"
diff -u "$d/extra.txt" "$out/extra"
cat "$out/extra"
"$gp" -fq -s 512M < "$d/controls.gp"
"$gp" -fq -s 512M < "$d/cofactors.gp" > "$out/mask"
c++ -O3 -std=c++17 -Wall -Wextra "$d/exact.cpp" -o "$out/exact"
"$out/exact" < "$out/mask" > "$out/counts"
diff -u "$d/exact.txt" "$out/counts"
tail -2 "$out/counts"
