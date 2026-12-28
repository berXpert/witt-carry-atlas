#!/bin/sh
set -eu
d=research/chapter14/formal9
out=$(mktemp -d)
trap 'rm -f "$out/inputs" "$out/Dimension.olean" "$out/Pair.olean"; rmdir "$out"' EXIT
if [ "${1:-}" != --lean ]; then
  "${1:-gp}" -fq -s 512M < "$d/entries.gp" > "$out/inputs" 2>&1
  cat research/signed/retention/replay.txt "$d/replay.txt" | diff -u - "$out/inputs"
fi
cd lean
export LEAN_PATH="$out"
for unit in 2/Dimension 8/Pair
do
  src=../research/chapter14/formal$unit
  lean -DwarningAsError=true -R "${src%/*}" -o "$out/${unit#*/}.olean" "$src.lean"
done
lean -DwarningAsError=true ../"$d"/Scaling.lean
