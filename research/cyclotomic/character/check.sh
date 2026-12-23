#!/bin/sh
# Run in the repository root. The optional full replay repeats the tenth-level product.
set -eu
gp=${1:-gp}
py=${FLINT_PYTHON:-python3}
c=research/cyclotomic
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ten" "$tmp"/*.txt; rmdir "$tmp"' EXIT
"$py" -B "$c/vanishing/check.py" "$gp" > "$tmp/first.txt"
diff -u "$c/vanishing/replay.txt" "$tmp/first.txt"
"$py" -B "$c/character/swap.py" "$gp"
"$py" -B "$c/directionsums/sums.py" "$gp" > "$tmp/sums.txt"
diff -u "$c/directionsums/replay.txt" "$tmp/sums.txt"
sh "$c/annihilator/check.sh"
"$py" -B "$c/character/models.py" > "$tmp/models.txt"
diff -u "$c/character/models.txt" "$tmp/models.txt"
"$py" -B "$c/character/compare.py" "$gp"
case ${2:-} in
    "") exit 0 ;;
    --full) ;;
    *) echo "usage: sh check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
"${CXX:-c++}" -std=c++17 -O3 -pthread -Wall -Wextra -Werror -DLEVEL_TEN "$c/density/paired.cpp" -o "$tmp/ten"
"$py" -B "$c/character/verify10.py" "$gp" "$tmp/ten" > "$tmp/ten.txt"
diff -u "$c/character/replay.txt" "$tmp/ten.txt"
tail -2 "$tmp/ten.txt"
