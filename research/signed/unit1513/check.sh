#!/bin/sh
# Additional 14.6 checks, run from the repository root.
set -eu
gp=${1:-gp}
d=research/signed
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh $d/unit1513/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
for study in at17 at89; do
    sh "$d/$study/check.sh" "$gp"
done
if [ "${2:-}" = --full ]; then
    sh "$d/good1513/check.sh" "$gp" --full
    PYTHONPATH="$d/sha1513" "${FLINT_PYTHON:-python3}" -B \
        -c 'import real; real.main(deep=True)' > "$tmp"
    diff -u "$d/unit1513/real.txt" "$tmp"
    python3 -B "$d/unit1513/projected.py" > "$tmp"
    diff -u "$d/unit1513/projected.txt" "$tmp"
else
    sh "$d/good1513/check.sh" "$gp"
fi
python3 -B "$d/unit1513/check.py" > "$tmp"
diff -u "$d/unit1513/comparison.txt" "$tmp"
echo "E1513 primary and projected scalar checks passed."
