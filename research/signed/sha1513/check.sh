#!/bin/sh
# Run from the repository root. Full replay needs python-flint 0.9.0.
set -eu
gp=${1:-gp}
d=research/signed/sha1513
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
python3 -B research/signed/lattice1513/check.py
sh research/signed/descent1513/check.sh
sh research/signed/factor1513/check.sh "$gp" "${2:-}"
"$gp" -fq -s 512M "$d/audit.gp" > "$tmp" 2>&1
diff -u "$d/audit.txt" "$tmp"
if [ "${2:-}" = --full ]; then
    "${FLINT_PYTHON:-python3}" -B "$d/real.py" > "$tmp"
    diff -u "$d/real.txt" "$tmp"
    for study in good five; do
        "$gp" -fq -s 512M "$d/$study.gp" > "$tmp" 2>&1
        diff -u "$d/$study.txt" "$tmp"
    done
fi
echo "E1513 lattice, 2-descent and scalar checks passed."
