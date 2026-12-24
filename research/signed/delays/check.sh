#!/bin/sh
# Run from the repository root.
set -eu
gp=${1:-gp}
d=research/signed
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh $d/delays/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
sh "$d/recursive/check.sh" "$gp"
sh "$d/deepzeros/check.sh" "$gp" "${2:-}"
sh "$d/fourtrits/check.sh" "$gp" "${2:-}"
if [ "${2:-}" = --full ]; then
    python3 -B "$d/delays/higher.py" > "$tmp"
    diff -u "$d/delays/higher.txt" "$tmp"
    "$gp" -fq -s 512M "$d/delays/degrees.gp" > "$tmp" 2>&1
    diff -u "$d/delays/degrees.txt" "$tmp"
fi
python3 -B "$d/delays/cross.py" > "$tmp"
diff -u "$d/delays/cross.txt" "$tmp"
echo "Chapter 14 recursive moments, character traces and 74-twist checks passed."
