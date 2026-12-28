#!/bin/sh
set -eu
here=research/chapter14/rank4
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/models.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
diff -u "$here/replay.txt" "$out"
echo 'Verified both weight-16 models and local 2-descent inputs.'
if [ "${2:-}" = "--attempt" ]; then
  cat "$here/models.gp" "$here/attempt.gp" | "${1:-gp}" -fq -s 512M
fi
