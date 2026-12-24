#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
for script in cubic.gp reciprocity.gp; do
  for d in 91 97; do
    { echo "d=$d;"; cat "$script"; } | "${1:-gp}" -fq -s 512M >> "$tmp" 2>&1
  done
done
diff -u replay.txt "$tmp"
cat "$tmp"
