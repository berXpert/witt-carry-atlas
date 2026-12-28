#!/bin/sh
set -eu
d=research/chapter14/formal8
out=$(mktemp -d)
trap 'rm -f "$out/inputs" "$out/Dimension.olean"; rmdir "$out"' EXIT
if [ "${1:-}" != --lean ]; then
  "${1:-gp}" -fq -s 512M < "$d/pair.gp" > "$out/inputs" 2>&1
  cat research/signed/retention/replay.txt "$d/replay.txt" | diff -u - "$out/inputs"
fi
cd lean
src=../research/chapter14/formal2
lean -DwarningAsError=true -R "$src" -o "$out/Dimension.olean" "$src/Dimension.lean"
LEAN_PATH="$out" lean -DwarningAsError=true ../"$d"/Pair.lean
