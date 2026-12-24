#!/bin/sh
# Run at the repository root.
set -eu
gp=${1:-gp}
d=research/signed
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
    ""|--full) ;;
    *) exit 1 ;;
esac
sh "$d/degree20/check.sh" "$gp" "${2:-}"
sh "$d/unbounded/check.sh"
sh "$d/cubicgains/check.sh" "$gp"
d="$d/cubictower"
"$gp" -fq "$d/lattices.gp" > "$tmp" 2>&1
diff -u "$d/search.txt" "$tmp"
"$gp" -fq "$d/points.gp" > "$tmp" 2>&1
diff -u "$d/points.txt" "$tmp"
"$gp" -fq "$d/rank.gp" > "$tmp" 2>&1
diff -u "$d/rank.txt" "$tmp"
for name in proof dimensions; do
    python3 -B "$d/$name.py" > "$tmp"
    diff -u "$d/$name.txt" "$tmp"
done
if [ "${2:-}" = --full ]; then
    "$gp" -fq -s 2048M "$d/degree.gp" > "$tmp" 2>&1
    diff -u "$d/degree.txt" "$tmp"
fi
echo "Degree 20, finite Selmer formulas and cubic ranks checked."
