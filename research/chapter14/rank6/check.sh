#!/bin/sh
set -eu
here=research/chapter14/rank6
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/characters.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/chapter14/rank4/replay.txt research/chapter14/rank5/replay.txt "$here/replay.txt" | diff -u - "$out"
echo 'Verified four dyadic witnesses and both sets of independent ray characters.'
if [ "${2:-}" = "--full" ]; then
  "${1:-gp}" -fq -s 512M < "$here/certify6.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
  tail -3 "$out"
  test "$(tail -3 "$out" | head -1)" = "start [4, 2, 2]"
  test "$(tail -2 "$out" | head -1)" = "1"
fi
