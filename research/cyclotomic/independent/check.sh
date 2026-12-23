#!/bin/sh
set -eu
c=research/cyclotomic
if [ "$#" -eq 2 ] && [ "$1" = --gp ]; then
    gp=$2
elif [ "$#" -ne 0 ]; then
    echo "usage: sh $0 [--gp PATH]" >&2
    exit 2
fi
tmp=$(mktemp -d)
trap 'rm -f "$tmp/data" "$tmp/err" "$tmp/expected"; rmdir "$tmp"' EXIT
gp_test() {
    "$gp" -fq -s 256M "$1" >"$tmp/data" 2>"$tmp/err" || {
        cat "$tmp/err" "$tmp/data" >&2
        exit 1
    }
    if [ -s "$tmp/err" ]; then cat "$tmp/err" >&2; exit 1; fi
    diff -u "$2" "$tmp/data"
    cat "$tmp/data"
}
if [ "$#" -eq 2 ]; then
    gp_test "$c/five/fields.gp" "$c/five/replay.txt"
    tail -n 2 "$c/primary/sweep.txt" >"$tmp/expected"
    gp_test "$c/primary/exceptional.gp" "$tmp/expected"
    head -n 2 "$c/independent/replay.txt" >"$tmp/expected"
    gp_test "$c/independent/crosscheck.gp" "$tmp/expected"
else
    echo "Skipping PARI field certificates and optional moment cross-checks."
fi
python3 -B "$c/five/bounds.py"
(cd lean && lean --version && lean -DwarningAsError=true ../research/cyclotomic/rigidity/Unit.lean)
python3 -B "$c/primary/check.py"
for pair in unit independent; do
    python3 -B "$c/$pair/check.py" >"$tmp/data"
    diff -u "$c/$pair/replay.txt" "$tmp/data"
    cat "$tmp/data"
done
