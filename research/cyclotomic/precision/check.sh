#!/bin/sh
set -eu
c=research/cyclotomic
tmp=$(mktemp -d)
trap 'rm -f "$tmp/result" "$tmp/err"; rmdir "$tmp"' EXIT
gp_check() {
    "$gp" -fq -s 256M "$1" >"$tmp/result" 2>"$tmp/err" || {
        cat "$tmp/err" "$tmp/result" >&2
        exit 1
    }
    if test -s "$tmp/err"; then
        cat "$tmp/err" >&2
        exit 1
    fi
    diff -u "$2" "$tmp/result"
    cat "$tmp/result"
}
if [ "$#" -eq 2 ] && [ "$1" = --gp ]; then
    gp=$2
    gp_check "$c/selmer/descent.gp" "$c/selmer/replay.txt"
    gp_check "$c/precision/extend.gp" "$c/precision/extended.json"
elif [ "$#" -eq 0 ]; then
    echo "Archived GP data only. Pass --gp PATH to certify the class group and repeat the 24-trit test."
else
    echo "usage: sh $0 [--gp PATH]" >&2
    exit 2
fi
python3 -B "$c/selmer/check.py"
python3 -B "$c/scalar/check.py"
(cd lean && lean --version && lean -DwarningAsError=true ../research/cyclotomic/transport/Carry.lean)
python3 -B "$c/transport/replay.py"
python3 -B "$c/precision/check.py" >"$tmp/result"
diff -u "$c/precision/results.txt" "$tmp/result"
cat "$tmp/result"
