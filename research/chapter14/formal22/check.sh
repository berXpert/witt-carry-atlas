#!/bin/sh
set -eu
d=research/chapter14/formal22
prev=research/chapter14/formal21
base=research/chapter14/formal20
out=$(mktemp -d)
trap 'rm -f "$out/inputs" "$out/generated" "$out/Data20.olean" "$out/Data21.olean" "$out/Data22.olean" "$out/Inverse.olean" "$out/Schur.olean"; rmdir "$out"' EXIT
if [ "${1:-}" != --lean ]; then
  "${1:-gp}" -fq -s 512M < "$d/extract.gp" > "$out/inputs" 2>&1
  cat research/signed/retention/replay.txt research/chapter14/rank21/replay.txt \
    "$d/replay.txt" | diff -u - "$out/inputs"
  python3 "$d/generate.py" "$out/inputs" > "$out/generated"
  diff -u "$d/Data22.lean" "$out/generated"
fi
cd lean
export LEAN_PATH="$out"
compile_module() {
  lean -DwarningAsError=true -R "../$1" -o "$out/$2.olean" "../$1/$2.lean"
}
lean -DwarningAsError=true "../$d/Tail.lean"
compile_module "$base" Data20
compile_module "$base" Inverse
compile_module "$prev" Data21
compile_module "$prev" Schur
compile_module "$d" Data22
lean -DwarningAsError=true "../$d/Extended.lean"
