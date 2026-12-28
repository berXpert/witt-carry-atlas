#!/bin/sh
set -eu
d=research/chapter14/formal21
prev=research/chapter14/formal20
out=$(mktemp -d)
trap 'rm -f "$out/inputs" "$out/generated" "$out/Data20.olean" "$out/Data21.olean" "$out/Inverse.olean"; rmdir "$out"' EXIT
if [ "${1:-}" != --lean ]; then
  "${1:-gp}" -fq -s 512M < "$d/extract.gp" > "$out/inputs" 2>&1
  cat research/signed/retention/replay.txt research/chapter14/rank17/replay.txt \
    research/chapter14/rank19/replay.txt "$prev/replay.txt" "$d/replay.txt" | diff -u - "$out/inputs"
  for dir in "$prev" "$d"; do
    python3 "$dir/generate.py" "$out/inputs" > "$out/generated"
    diff -u "$dir/Data${dir##*formal}.lean" "$out/generated"
  done
fi
cd lean
export LEAN_PATH="$out"
compile_module() {
  lean -DwarningAsError=true -R "../$1" -o "$out/$2.olean" "../$1/$2.lean"
}
compile_module "$prev" Data20
compile_module "$prev" Inverse
compile_module "$d" Data21
lean -DwarningAsError=true "../$d/Schur.lean"
