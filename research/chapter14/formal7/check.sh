#!/bin/sh
set -eu
d=research/chapter14/formal6
out=$(mktemp -d)
trap 'rm -f "$out"/*; rmdir "$out"' EXIT
if [ "${1:-}" != --lean ]; then
  "${1:-gp}" -fq -s 512M < "$d/extract.gp" > "$out/inputs" 2>&1
  cat research/signed/retention/replay.txt "$d/replay.txt" | diff -u - "$out/inputs"
  python3 "$d/generate.py" "$out/inputs" > "$out/generated"
  diff -u "$d/Entries.lean" "$out/generated"
fi
cd lean
export LEAN_PATH="$out"
for unit in 2/Dimension 3/Projection 4/Failure 5/Lift 6/Entries 6/Matrix
do
  src=../research/chapter14/formal$unit
  lean -DwarningAsError=true -R "${src%/*}" -o "$out/${unit#*/}.olean" "$src.lean"
done
lean -DwarningAsError=true ../research/chapter14/formal7/Positive.lean
