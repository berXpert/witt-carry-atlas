#!/bin/sh
set -eu
gp=${1:-gp}
d=research/signed/quartic
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
python3 -B "$d/readout.py" > "$tmp"
diff -u "$d/valuations.csv" "$tmp"
if [ "${2:-}" = --full ]; then
    python3 -B "$d/finite.py"
    "$gp" -fq -s 3072M "$d/sweep.gp" > "$tmp" 2>&1
    diff -u "$d/replay.txt" "$tmp"
fi
echo "Quartic comparisons checked on all 38 twists including the original eight."
