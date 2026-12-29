#!/bin/sh
set -eu
out=$(mktemp -d)
trap 'rm -f "$out/Planes.olean"; rmdir "$out"' EXIT
cd lean
export LEAN_PATH="$out"
lean -DwarningAsError=true -R ../research/chapter14/formal24 -o "$out/Planes.olean" ../research/chapter14/formal24/Planes.lean
lean -DwarningAsError=true ../research/chapter14/formal28/Reading.lean
