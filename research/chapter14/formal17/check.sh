#!/bin/sh
set -eu
cd "$(dirname "$0")/../../../lean"
out=$(mktemp -d)
trap 'rm -f "$out/Plane.olean"; rmdir "$out"' EXIT
src=../research/chapter14/formal15
lean -DwarningAsError=true -R "$src" -o "$out/Plane.olean" "$src/Plane.lean"
LEAN_PATH="$out" lean -DwarningAsError=true ../research/chapter14/formal17/Weighted.lean
