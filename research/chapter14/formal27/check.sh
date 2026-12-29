#!/bin/sh
set -eu
out=$(mktemp -d)
trap 'rm -f "$out/Planes.olean" "$out/Counts.olean" "$out/Bounds.olean" "$out/Symmetric.olean"; rmdir "$out"' EXIT
cd lean
export LEAN_PATH="$out"
compile_module() {
  lean -DwarningAsError=true -R "../research/chapter14/$1" -o "$out/$2.olean" "../research/chapter14/$1/$2.lean"
}
compile_module formal24 Planes
compile_module formal24 Counts
compile_module formal25 Bounds
compile_module formal26 Symmetric
lean -DwarningAsError=true ../research/chapter14/formal27/Witness.lean
