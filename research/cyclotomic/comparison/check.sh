#!/bin/sh
set -eu
c=research/cyclotomic
gp=
if [ "$#" -eq 2 ] && [ "$1" = --gp ]; then
    gp=$2
elif [ "$#" -ne 0 ]; then
    echo "usage: sh $0 [--gp PATH]" >&2
    exit 2
fi
tmp=$(mktemp -d)
trap 'rm -f "$tmp/data" "$tmp/err"; rmdir "$tmp"' EXIT
replay() {
    folder=$1
    shift
    "$@" > "$tmp/data" || return 1
    diff -u "$c/$folder/replay.txt" "$tmp/data" || return 1
    echo "$folder replay passed"
}
replay seventeen python3 -B "$c/seventeen/check.py"
replay global python3 -B "$c/global/real.py"
replay comparison python3 -B "$c/comparison/coordinates.py"
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/global/Diagonal.lean)
if [ -n "$gp" ]; then
    replay seventeen "$gp" -fq "$c/seventeen/branch.gp" 2>"$tmp/err" || {
        cat "$tmp/err" >&2
        exit 1
    }
    if [ -s "$tmp/err" ]; then cat "$tmp/err" >&2; exit 1; fi
    replay class17 "${FLINT_PYTHON:-python3}" -B "$c/class17/certify.py" "$gp"
else
    echo "Skipping the PARI symbol replay and the PARI/Arb class-number certificate."
fi
replay points python3 -B "$c/points/pairing.py" --full
