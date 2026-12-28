#!/bin/sh
set -eu
d=../research/chapter14/formal24
out=$(mktemp -d)
trap 'rm -f "$out/Planes.olean"; rmdir "$out"' EXIT
cd lean
lean -DwarningAsError=true -R "$d" -o "$out/Planes.olean" "$d/Planes.lean"
LEAN_PATH="$out" lean -DwarningAsError=true "$d/Counts.lean"
