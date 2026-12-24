#!/bin/sh
# Run from the repository root. Use absolute paths when overriding GP or LEAN_PROJECT.
set -eu
gp=${1:-gp}
case ${2:-} in
  ""|--full) ;;
  *) echo "usage: sh $0 /path/to/gp [--full]" >&2; exit 1 ;;
esac
sh research/signed/evensign/check.sh "$gp" "${2:-}"
sh research/signed/oddsign/check.sh "$gp"
sh research/signed/earlylayers/check.sh "$gp"
sh research/signed/generaltransport/check.sh "$gp"
sh research/cyclotomic/twistatlas/check.sh "$gp" "${2:-}"
sh research/cyclotomic/sharpformal/check.sh
