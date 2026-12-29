#!/bin/sh
set -eu
d=../research/chapter14/formal25
out=$(mktemp -d)
trap 'rm -f "$out/Planes.olean" "$out/Counts.olean" "$out/Bounds.olean" "$out/Panels.lean"; rmdir "$out"' EXIT
cd lean
export LEAN_PATH="$out"
compile_module() {
  lean -DwarningAsError=true -R "../research/chapter14/$1" -o "$out/$2.olean" "../research/chapter14/$1/$2.lean"
}
compile_module formal24 Planes
compile_module formal24 Counts
compile_module formal25 Bounds
python3 "$d/panels.py" > "$out/Panels.lean"
lean -DwarningAsError=true "$out/Panels.lean"
