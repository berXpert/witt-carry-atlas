#!/bin/sh
set -eu
out=$(mktemp -d)
trap 'rm -f "$out/Planes.olean"; rmdir "$out"' EXIT
cd lean
export LEAN_PATH="$out"
d=../research/chapter14
lean -DwarningAsError=true -R "$d/formal24" -o "$out/Planes.olean" "$d/formal24/Planes.lean"
lean -DwarningAsError=true "$d/formal30/Parity.lean"
