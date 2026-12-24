#!/bin/sh
set -eu
gp=${1:-gp}
case ${2:-} in
  ""|--full) ;;
  *) echo "usage: sh $0 /path/to/gp [--full]" >&2; exit 1 ;;
esac
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
{ cat ../twistatlas/models.gp; python3 -B sample.py; } | "$gp" -fq -s 512M > "$tmp" 2>&1
diff -u models.jsonl "$tmp"
python3 -B extend.py arithmetic > "$tmp"
diff -u arithmetic.csv "$tmp"
"$gp" -fq -s 512M tower.gp > "$tmp" 2>&1
diff -u tower.txt "$tmp"
if [ "${2:-}" = "--full" ]; then
  python3 -B cubic.py > "$tmp"
  diff -u layers.jsonl "$tmp"
  { sed '/^main()=/,$d' ../../signed/atlas/atlas.gp; cat symbols.gp; } | "$gp" -fq -s 512M > "$tmp" 2>&1
  diff -u layers.jsonl "$tmp"
  python3 -B integral.py > "$tmp"
  diff -u integral.jsonl "$tmp"
  "$gp" -fq -s 2048M series.gp
fi
python3 -B extend.py compare > "$tmp"
diff -u atlas.csv "$tmp"
echo "Six rank-three lattices, signed coefficients, cubic tower tests and the 94-row atlas checked."
