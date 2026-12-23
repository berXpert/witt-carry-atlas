#!/bin/sh
# Run the short comparison, or rebuild the local fields with --fields.
set -eu
gp=${1:-gp}
py=${FLINT_PYTHON:-python3}
c=research/cyclotomic
d=$c/compatibility
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/*.txt "$tmp"/child[2345] "$tmp"/odd[2345] "$tmp"/direct[2345]; rmdir "$tmp"' EXIT
python3 -B "$c/triplication/strict.py" >"$tmp/strict.txt"
python3 -B "$c/triplication/cm.py" >"$tmp/cm.txt"
diff -u "$c/triplication/strict.txt" "$tmp/strict.txt"
diff -u "$c/triplication/cm.txt" "$tmp/cm.txt"
"$py" -B "$c/robertnorm/rational.py" "$gp" >"$tmp/rational.txt"
diff -u "$c/robertnorm/rational.txt" "$tmp/rational.txt"
"$py" -B "$d/exact.py" "$gp" >"$tmp/exact.txt"
diff -u "$d/exact.txt" "$tmp/exact.txt"
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/parent/Parent.lean)
case ${2:-} in
    "") python3 -B "$d/compare.py"; exit 0 ;;
    --fields|--full) ;;
    *) echo "Usage: sh $d/check.sh /path/to/gp [--fields|--full]" >&2; exit 1 ;;
esac
(
    for n in 1 2 3 4; do
        r=$((n+1))
        "$py" -B "$d/child.py" "$gp" "$r" >"$tmp/child$r"
        head -2 "$tmp/child$r" >>"$tmp/child.txt"
        "$py" -B "$d/recover.py" "$gp" "$n" "$tmp/child$r" >>"$tmp/local.txt"
        if [ "$2" = "--full" ]; then
            "$py" -B "$d/child.py" "$gp" "$r" --full >"$tmp/direct$r"
            cmp "$tmp/direct$r" "$tmp/child$r"
        fi
    done
) & local_job=$!
(
    for n in 1 2 3 4; do
        r=$((n+1))
        "$py" -B "$d/child.py" "$gp" "$r" --odd >"$tmp/odd$r"
        head -2 "$tmp/odd$r" >>"$tmp/blocks.txt"
        "$py" -B "$d/recover.py" "$gp" "$n" "$tmp/odd$r" --odd >>"$tmp/odd.txt"
    done
) & odd_job=$!
(
    for n in 1 2 3 4; do
        "$py" -B "$c/triplication/parent.py" "$gp" "$n" >>"$tmp/parent.txt"
        "$py" -B "$c/robertnorm/torsion.py" "$gp" "$n" >>"$tmp/torsion.txt"
    done
) & parent_job=$!
failed=0
for job in "$local_job" "$odd_job" "$parent_job"; do
    wait "$job" || failed=1
done
[ "$failed" = 0 ]
diff -u "$c/triplication/replay.txt" "$tmp/parent.txt"
diff -u "$c/robertnorm/torsion.txt" "$tmp/torsion.txt"
for name in child local blocks odd; do
    diff -u "$d/$name.txt" "$tmp/$name.txt"
done
python3 -B "$d/compare.py" "$tmp"
