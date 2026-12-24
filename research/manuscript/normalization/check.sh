#!/bin/sh
# Replay the independent Fourier audit without using the level-32 symbol backend.
set -eu
base=$(dirname "$0")
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
"${FLINT_PYTHON:-python3}" -B "$base/check.py" "$@" > "$tmp"
diff -u "$base/replay.txt" "$tmp"
cat "$tmp"
