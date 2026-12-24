#!/bin/sh
set -eu
cd "$(dirname "$0")"
gp=${1:-gp}
case ${2:-} in
  "") full=0 ;;
  --full) full=1 ;;
  *) echo "usage: sh $0 /path/to/gp [--full]" >&2; exit 1 ;;
esac
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
{ echo "full=$full;"; cat descent.gp; } | "$gp" -fq -s 1024M >"$tmp" 2>&1 || { cat "$tmp"; exit 1; }
diff -u replay.txt "$tmp"
cat "$tmp"
if [ "$full" -eq 1 ]; then echo 'Class number certified without GRH.'; fi
if [ "$full" -eq 1 ]; then
  "$gp" -fq -s 2048M sums.gp >"$tmp" 2>&1 || { tail "$tmp"; exit 1; }
  diff -u sums.jsonl "$tmp"
fi
"${FLINT_PYTHON:-python3}" -B bounds.py >"$tmp"
diff -u bounds.txt "$tmp"
cat "$tmp"
