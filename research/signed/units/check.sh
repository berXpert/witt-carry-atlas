#!/bin/sh
set -eu
gp=${1:-gp}
d=research/signed/units
case ${2:-} in
  "") ;;
  --full)
    tmp=$(mktemp)
    trap 'rm -f "$tmp"' EXIT
    "$gp" -fq -s 512M "$d/anchor.gp" > "$tmp" 2>&1
    diff -u "$d/anchor.txt" "$tmp"
    "$gp" -fq -s 3072M "$d/higher.gp" > "$tmp" 2>&1
    diff -u "$d/higher.txt" "$tmp"
    ;;
  *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
python3 -B "$d/audit.py"
