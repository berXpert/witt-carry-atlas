#!/bin/sh
# From the repository root, run short checks or rebuild all numerical tables.
set -eu
gp=${1:-gp}
d=research/signed
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/reflection "$tmp"/compare "$tmp"/contact; rmdir "$tmp"' EXIT
case ${2:-} in
    ""|--full) ;;
    *) echo "usage: sh $d/check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
python3 -B "$d/reflection/moments.py" > "$tmp/reflection"
diff -u "$d/reflection/replay.txt" "$tmp/reflection"
sh "$d/formal/check.sh" "$gp"
python3 -B "$d/determinant/audit.py"
sh "$d/atlas/check.sh" "$gp" "${2:-}"
if [ "${2:-}" = --full ]; then
    "$gp" -fq -s 2048M "$d/determinant/compare.gp" > "$tmp/compare" 2>&1
    diff -u "$d/determinant/replay.txt" "$tmp/compare"
    "$gp" -fq -s 2048M "$d/determinant/contact.gp" > "$tmp/contact" 2>&1
    diff -u "$d/determinant/contact.txt" "$tmp/contact"
fi
sh "$d/balanced/check.sh"
sh "$d/quartic/check.sh" "$gp" "${2:-}"
sh "$d/contact/check.sh" "$gp" "${2:-}"
sh "$d/criterion/check.sh"
sh "$d/units/check.sh" "$gp" "${2:-}"
sh "$d/height323/check.sh" "$gp" "${2:-}"
sh "$d/unit-tests/check.sh" "$gp" "${2:-}"
sh "$d/sha1513/check.sh" "$gp" "${2:-}"
sh "$d/unit1513/check.sh" "$gp" "${2:-}"
sh "$d/delays/check.sh" "$gp" "${2:-}"
sh "$d/cubictower/check.sh" "$gp" "${2:-}"
sh "$d/tower424099/check.sh" "$gp" "${2:-}"
echo "Signed twist checks passed."
