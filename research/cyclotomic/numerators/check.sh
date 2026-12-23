#!/bin/sh
set -eu
c=research/cyclotomic
dir=$c/numerators
gp=
moments=no
while [ "$#" -gt 0 ]; do
    case "$1" in
        --gp) gp=${2:?supply path to gp}; shift 2 ;;
        --moments) moments=yes; shift ;;
        *) echo "usage: sh $0 [--gp PATH] [--moments]" >&2; exit 2 ;;
    esac
done
tmp=$(mktemp -d)
trap 'rm -f "$tmp/data" "$tmp/err" "$tmp/row"; rmdir "$tmp"' EXIT
check() {
    expected=$1
    shift
    python3 -B "$@" > "$tmp/data"
    diff -u "$expected" "$tmp/data"
    echo "$expected passed"
}
check "$c/divided/prediction.txt" "$c/divided/point.py"
check "$c/divided/replay.txt" "$c/divided/lift.py"
check "$c/reciprocity/replay.txt" "$c/reciprocity/check.py"
check "$dir/transitions.txt" "$dir/numerators.py"
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/orientation/Orientation.lean)
if [ -n "$gp" ]; then
    "$gp" -fq -s 500M "$dir/crosscheck.gp" >"$tmp/data" 2>"$tmp/err" || {
        cat "$tmp/err" "$tmp/data" >&2
        exit 1
    }
    if [ -s "$tmp/err" ]; then cat "$tmp/err" >&2; exit 1; fi
    diff -u "$dir/signed.txt" "$tmp/data"
    echo "PARI/GP signed values passed"
else
    echo "Skipping PARI/GP regeneration"
fi
if [ "$moments" = yes ]; then
    head -n 1 "$dir/signed.txt" >"$tmp/row"
    (cd "$c/independent" && python3 -B -c 'from lift import analytic; print("A", *analytic(54))') >"$tmp/data"
    diff -u "$tmp/row" "$tmp/data"
    echo "Independent analytic moment lift passed"
else
    echo "Skipping analytic moment regeneration"
fi
check "$dir/replay.txt" "$dir/compare.py"
cat "$tmp/data"
