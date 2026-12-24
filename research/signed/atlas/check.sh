#!/bin/sh
# Default replay verifies the saved table with continued fractions.
# --full also rebuilds the complete atlas from PARI rank bounds and modular symbols.
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/replay" "$tmp/raw" "$tmp/err" "$tmp/atlas" "$tmp/selection"; rmdir "$tmp"' EXIT
case ${2:-} in
    "") ;;
    --full)
        "${1:-gp}" -fq -s 512M atlas.gp > "$tmp/raw" 2> "$tmp/err" || {
            cat "$tmp/err" >&2
            exit 1
        }
        if [ -s "$tmp/err" ]; then
            cat "$tmp/err" >&2
            exit 1
        fi
        grep '^#' "$tmp/raw" > "$tmp/selection"
        grep -v '^#' "$tmp/raw" > "$tmp/atlas"
        diff -u selection.txt "$tmp/selection"
        diff -u atlas.csv "$tmp/atlas"
        ;;
    *) echo "usage: sh check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
python3 -B audit.py > "$tmp/replay"
diff -u replay.txt "$tmp/replay"
cat "$tmp/replay"
