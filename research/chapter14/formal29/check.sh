#!/bin/sh
set -eu
out=$(mktemp -d)
trap 'rm -f "$out/Planes.olean" "$out/Reading.olean"; rmdir "$out"' EXIT
cd lean
export LEAN_PATH="$out"
compile_module() {
  lean -DwarningAsError=true -R "../research/chapter14/$1" -o "$out/$2.olean" "../research/chapter14/$1/$2.lean"
}
compile_module formal24 Planes
compile_module formal28 Reading
lean -DwarningAsError=true ../research/chapter14/formal29/Filter.lean
