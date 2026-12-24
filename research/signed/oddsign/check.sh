#!/bin/sh
set -eu
cd "$(dirname "$0")"
gp=${1:-gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
for name in odd hilbert; do
  "$gp" -fq -s 1024M "$name.gp" > "$tmp" 2>&1 || { cat "$tmp"; exit 1; }
  if [ "$name" = odd ]; then expected=vectors; else expected=probes; fi
  diff -u "$expected.txt" "$tmp"
done
echo 'Two length-nine odd blocks and 72 Hilbert symbol rows checked.'
