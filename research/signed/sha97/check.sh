#!/bin/sh
set -eu
cd "$(dirname "$0")"
gp=${1:-gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
  "") ;;
  --full)
    "$gp" -fq -s 1024M cubic.gp > "$tmp" 2>&1 || { cat "$tmp"; exit 1; }
    diff -u sums.jsonl "$tmp" ;;
  *) echo "usage: sh check.sh [gp [--full]]" >&2; exit 1 ;;
esac
"${FLINT_PYTHON:-python3}" -B certify.py > "$tmp"
diff -u replay.txt "$tmp"
cat "$tmp"
