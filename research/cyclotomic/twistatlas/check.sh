#!/bin/sh
set -eu
gp=${1:-gp}
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh research/cyclotomic/twistatlas/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B ../controlproof/check.py
sh ../../signed/descent1513/check.sh
{ cat models.gp; python3 -B points.py; } | "$gp" -fq -s 512M > "$tmp" 2>&1
diff -u models.jsonl "$tmp"
python3 -B atlas.py arithmetic > "$tmp"
diff -u arithmetic.csv "$tmp"
if [ "${2:-}" = "--full" ]; then
  python3 -B layers.py > "$tmp"
  diff -u layers.jsonl "$tmp"
  python3 -B analytic.py > "$tmp"
  diff -u analytic.jsonl "$tmp"
  { sed '/^main()=/,$d' ../../signed/atlas/atlas.gp; cat new.gp; } | "$gp" -fq -s 3072M > "$tmp" 2>&1
  diff -u new.jsonl "$tmp"
  python3 -B ../../signed/unit-tests/logs.py 2329 3026 > "$tmp"
  diff -u moments.txt "$tmp"
fi
python3 -B atlas.py compare > "$tmp"
diff -u atlas.csv "$tmp"
echo "88 full point lattices, split descents and ten-trit signed comparisons checked."
