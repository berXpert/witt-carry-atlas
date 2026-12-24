#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B verify.py "${1:-gp}" > "$tmp"
diff -u ledger.csv "$tmp"
echo 'Verified 18 exact Hesse rows (15 at rank two) and 11 prime-triple lower bounds.'
