#!/bin/sh
# Run from the repository root. No PARI dependency in this test.
set -eu
d=research/signed/fourtrits
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
    "") ;;
    --full)
        python3 -B "$d/anchor.py" > "$tmp"
        diff -u "$d/anchors.txt" "$tmp"
        python3 -B "$d/trace.py" --generate > "$tmp"
        diff -u "$d/traces.txt" "$tmp"
        ;;
    *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
python3 -B "$d/trace.py" > "$tmp"
diff -u "$d/replay.txt" "$tmp"
echo "Four extra trits on E265 and E1003 recovered from character traces."
