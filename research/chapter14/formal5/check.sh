#!/bin/sh
set -eu
cd "$(dirname "$0")/../../../lean"
out=$(mktemp -d)
trap 'rm -f "$out/Projection.olean" "$out/Failure.olean"; rmdir "$out"' EXIT
export LEAN_PATH="$out"
for unit in 3/Projection 4/Failure
do
  src=../research/chapter14/formal$unit
  lean -DwarningAsError=true -R "${src%/*}" -o "$out/${unit#*/}.olean" "$src.lean"
done
lean -DwarningAsError=true ../research/chapter14/formal5/Lift.lean
