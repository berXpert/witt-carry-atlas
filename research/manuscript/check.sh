#!/bin/sh
# Recheck the arithmetic inputs and all four Lean modules.
set -eu
cd "$(dirname "$0")/../.."
gp=${1:-gp}
case ${2:-} in
  ""|--full) ;;
  *) echo "usage: sh $0 /path/to/gp [--full]" >&2; exit 1 ;;
esac
sh research/signed/fixedrank/check.sh "$gp"
sh research/signed/nonvanish/check.sh
sh research/signed/hessepair/check.sh "$gp"
sh research/signed/earlylayers/check.sh "$gp"
sh research/signed/rank97/check.sh "$gp"
sh research/signed/sha97/check.sh "$gp" "${2:-}"
sh research/cyclotomic/interpolationformal/check.sh
