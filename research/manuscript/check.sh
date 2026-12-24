#!/bin/sh
# Recheck the arithmetic inputs and the five manuscript modules.
set -eu
cd "$(dirname "$0")/../.."
gp=${1:-gp}
case ${2:-} in
  ""|--full) ;;
  *) echo "usage: sh $0 /path/to/gp [--full]" >&2; exit 1 ;;
esac
sh research/signed/fixedrank/check.sh "$gp"
sh research/signed/boundsreview/check.sh "$gp"
sh research/signed/localrank/check.sh "$gp"
sh research/signed/lowered/check.sh "$gp"
sh research/signed/excess/check.sh "$gp"
sh research/signed/retention/check.sh "$gp"
sh research/signed/excessone/check.sh "$gp" "${2:-}"
sh research/signed/sectiondivision/check.sh "$gp"
sh research/signed/lowerreview/check.sh
sh research/signed/nonvanish/check.sh
sh research/signed/hessepair/check.sh "$gp"
sh research/signed/earlylayers/check.sh "$gp"
sh research/signed/rank97/check.sh "$gp"
sh research/signed/sha97/check.sh "$gp" "${2:-}"
python3 -B research/manuscript/check.py
python3 -B research/manuscript/models.py
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B research/manuscript/proofs/review.py > "$tmp"
diff -u research/manuscript/proofs/replay.txt "$tmp"
cat "$tmp"
sh research/manuscript/normalization/check.sh "$gp"
sh research/manuscript/lean/check.sh
