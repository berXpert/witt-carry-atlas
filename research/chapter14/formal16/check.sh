#!/bin/sh
set -eu
d=research/chapter14/formal16
if [ "${1:-}" != --lean ]; then
  sh research/chapter14/rank15/check.sh "${1:-gp}"
  python3 -B "$d/compare.py"
fi
cd lean
out=$(mktemp -d)
trap 'rm -f "$out/Plane.olean"; rmdir "$out"' EXIT
src=../research/chapter14/formal15
lean -DwarningAsError=true -R "$src" -o "$out/Plane.olean" "$src/Plane.lean"
LEAN_PATH="$out" lean -DwarningAsError=true ../"$d"/Kernel.lean
