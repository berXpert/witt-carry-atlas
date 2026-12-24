#!/bin/sh
set -eu
cd "$(dirname "$0")"
gp=${1:-gp}
case ${2:-} in
  "") full=0 ;;
  --full) full=1 ;;
  *) echo "usage: sh $0 /path/to/gp [--full]" >&2; exit 1 ;;
esac
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
{ cat dyadic.gp; grep '^test([0-9]' ../fixedrank/family.gp; echo quit; } |
  "$gp" -fq > "$tmp/lower" 2>&1 || { cat "$tmp/lower"; exit 1; }
diff -u lower.txt "$tmp/lower"
cat "$tmp/lower"
{ echo "full=$full;"; cat witness.gp; } |
  "$gp" -fq -s 1024M > "$tmp/data" 2>&1 || { cat "$tmp/data"; exit 1; }
if [ "$full" = 1 ]; then
  diff -u data.jsonl "$tmp/data"
else
  head -2 data.jsonl > "$tmp/models"
  diff -u "$tmp/models" "$tmp/data"
fi
"${FLINT_PYTHON:-python3}" -B verify.py > "$tmp/rows"
diff -u replay.txt "$tmp/rows"
grep '^M ' "$tmp/rows"
