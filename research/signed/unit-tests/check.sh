#!/bin/sh
# Run from the repository root.
set -eu
d=research/signed/unit-tests
gp=${1:-gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
python3 -B "$d/compare.py" > "$tmp"
diff -u "$d/comparison.csv" "$tmp"
if [ "${2:-}" = --full ]; then
    # Reuse the original definitions, leaving out their original sample drivers.
    { sed '/^main()=/,$d' research/signed/atlas/atlas.gp; cat "$d/layers.gp"; } |
        "$gp" -fq -s 512M > "$tmp" 2>&1
    diff -u "$d/layers.txt" "$tmp"
    for n in 14 17; do
        { echo "work=$n;"; sed '/^run()=/,$d' research/signed/quartic/sweep.gp; cat "$d/scan.gp"; } |
            "$gp" -fq -s 3072M > "$tmp" 2>&1
        diff -u "$d/replay.txt" "$tmp"
    done
    python3 -B "$d/logs.py" > "$tmp"
    diff -u "$d/moments.txt" "$tmp"
fi
echo "74 height pairs and quartic predictions checked, including 36 new twists."
