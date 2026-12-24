#!/bin/sh
# From the repository root. The full check also regenerates GP inputs.
set -eu
gp=${1:-gp}
d=research/cyclotomic/universal
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
  --full)
    "$gp" -fq -s 3072M < "$d/fresh.gp" > "$tmp" 2>&1
    diff -u "$d/fresh.txt" "$tmp"
    sh research/cyclotomic/rankcontrols/check.sh "$gp" ;;
  "") sh research/cyclotomic/rankcontrols/check.sh ;;
  *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
python3 -B research/cyclotomic/controlproof/check.py
python3 -B "$d/test.py" > "$tmp"
diff -u "$d/replay.txt" "$tmp"
cat "$tmp"
sh research/signed/selmertransport/check.sh "$gp"
sh research/signed/degree30/check.sh "$gp"
sh research/cyclotomic/universalformal/check.sh
