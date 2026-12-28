#!/bin/sh
set -eu
cd "$(dirname "$0")"
log=$(mktemp)
trap 'rm -f "$log"' EXIT
"${1:-gp}" -fq -s 256M segmented.gp > "$log" 2>&1 || { cat "$log"; exit 1; }
"${FLINT_PYTHON:-python3}" -B verify.py "$log"
