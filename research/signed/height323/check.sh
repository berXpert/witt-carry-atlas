#!/bin/sh
# Run from the repository root. Pass GP path and optionally --full.
set -eu
d=research/signed/height323
gp=${1:-gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
"$gp" -fq "$d/descent.gp" > "$tmp" 2>&1
python3 -B "$d/height.py" >> "$tmp"
diff -u "$d/points.txt" "$tmp"
python3 -B "$d/verify.py"
if [ "${2:-}" = --full ]; then
    python3 -B "$d/analytic.py" > "$tmp"
    "$gp" -fq -s 3072M "$d/compare.gp" >> "$tmp" 2>&1
    diff -u "$d/comparison.txt" "$tmp"
fi
echo "E323 point, height and scalar checks passed."
