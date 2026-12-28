#!/bin/sh
set -eu
cd "$(dirname "$0")/../../../lean"
out=$(mktemp -d)
trap 'rm -f "$out"/*.olean; rmdir "$out"' EXIT
export LEAN_PATH="$out"
for unit in 2/Dimension 8/Pair 9/Scaling 10/Pivot 12/Two
do
  src=../research/chapter14/formal$unit
  lean -DwarningAsError=true -R "${src%/*}" -o "$out/${unit#*/}.olean" "$src.lean"
done
lean -DwarningAsError=true ../research/chapter14/formal13/Free.lean
