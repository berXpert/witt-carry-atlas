#!/bin/sh
# Run the short checks, or regenerate both independent split-prime transcripts.
set -eu
gp=${1:-gp}
py=${FLINT_PYTHON:-python3}
c=research/cyclotomic
tmp=$(mktemp -d)
trap 'rm -f "$tmp/eight" "$tmp/nine" "$tmp"/*.txt; rmdir "$tmp"' EXIT
"$py" -B "$c/rootdegree/check.py" > "$tmp/breaks.txt"
diff -u "$c/rootdegree/replay.txt" "$tmp/breaks.txt"
"$py" -B "$c/sublinear/directions.py" "$gp" > "$tmp/directions.txt"
diff -u "$c/sublinear/replay.txt" "$tmp/directions.txt"
sh "$c/degreeformal/check.sh"
"$py" -B "$c/ninth/compare.py"
case ${2:-} in
    "") exit 0 ;;
    --full) ;;
    *) echo "usage: sh check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
for job in eight nine; do
    if [ "$job" = eight ]; then
        driver=$c/density/verify.py
        expected=$c/density/replay.txt
        set --
    else
        driver=$c/ninth/verify9.py
        expected=$c/ninth/replay.txt
        set -- -DLEVEL_NINE
    fi
    "${CXX:-c++}" -std=c++17 -O3 -pthread -Wall -Wextra -Werror "$@" "$c/density/paired.cpp" -o "$tmp/$job"
    "$py" -B "$driver" "$gp" "$tmp/$job" > "$tmp/$job.txt"
    diff -u "$expected" "$tmp/$job.txt"
    tail -2 "$tmp/$job.txt"
done
