#!/bin/sh
set -eu
d=research/chapter14/formal18
if [ "${1:-}" != --lean ]; then
  sh research/chapter14/rank17/check.sh "${1:-gp}"
  python3 -B "$d/compare.py"
fi
cd lean
out=$(mktemp -d)
trap 'rm -f "$out/Plane.olean" "$out/Weighted.olean"; rmdir "$out"' EXIT
export LEAN_PATH="$out"
for unit in 15/Plane 17/Weighted
do
  src=../research/chapter14/formal$unit
  lean -DwarningAsError=true -R "${src%/*}" -o "$out/${unit#*/}.olean" "$src.lean"
done
lean -DwarningAsError=true ../"$d"/Repeated.lean
