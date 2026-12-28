#!/bin/sh
set -eu
d=research/chapter14/formal20
out=$(mktemp -d)
trap 'rm -f "$out/inputs" "$out/generated" "$out/Data20.olean"; rmdir "$out"' EXIT
if [ "${1:-}" != --lean ]; then
  "${1:-gp}" -fq -s 512M < "$d/extract.gp" > "$out/inputs" 2>&1
  cat research/signed/retention/replay.txt research/chapter14/rank17/replay.txt \
    research/chapter14/rank19/replay.txt "$d/replay.txt" | diff -u - "$out/inputs"
  python3 "$d/generate.py" "$out/inputs" > "$out/generated"
  diff -u "$d/Data20.lean" "$out/generated"
fi
cd lean
lean -DwarningAsError=true -R ../"$d" -o "$out/Data20.olean" ../"$d"/Data20.lean
LEAN_PATH="$out" lean -DwarningAsError=true ../"$d"/Inverse.lean
