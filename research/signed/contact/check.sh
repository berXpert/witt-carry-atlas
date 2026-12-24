#!/bin/sh
set -eu
gp=${1:-gp}
d=research/signed/contact
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
"$gp" -fq research/signed/cubic/rank.gp > "$tmp" 2>&1
grep -Fx 'rank >= 2 + 4' "$tmp"
"$gp" -fq "$d/rank.gp" > "$tmp" 2>&1
diff -u "$d/rank.txt" "$tmp"
python3 -B "$d/audit.py"
if [ "${2:-}" = --full ]; then
    "$gp" -fq -s 512M "$d/jets.gp" > "$tmp" 2>&1
    diff -u "$d/jets.txt" "$tmp"
fi
