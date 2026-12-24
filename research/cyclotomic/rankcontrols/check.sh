#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -f "$tmp/replay" "$tmp/pari" "$tmp/err"; rmdir "$tmp"' EXIT
if [ "$#" -gt 0 ]; then
    "$1" -fq -s 1536M "$here/controls.gp" </dev/null >"$tmp/pari" 2>"$tmp/err" || {
        cat "$tmp/err" >&2
        exit 1
    }
    if [ -s "$tmp/err" ]; then
        cat "$tmp/err" >&2
        exit 1
    fi
    diff -u "$here/pari.jsonl" "$tmp/pari"
fi
python3 -B "$here/replay.py" >"$tmp/replay"
diff -u "$here/replay.txt" "$tmp/replay"
cat "$tmp/replay"
