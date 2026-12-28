#!/bin/sh
set -eu
d=research/chapter14/formal19
out=$(mktemp -d)
trap 'rm -f "$out/inputs" "$out/generated" "$out/Entries.olean"; rmdir "$out"' EXIT
if [ "${1:-}" != --lean ]; then
  "${1:-gp}" -fq -s 512M < "$d/extract.gp" > "$out/inputs" 2>&1
  cat research/signed/retention/replay.txt research/chapter14/rank17/replay.txt \
    research/chapter14/rank18/replay.txt "$d/replay.txt" | diff -u - "$out/inputs"
  python3 "$d/generate.py" "$out/inputs" > "$out/generated"
  diff -u "$d/Entries.lean" "$out/generated"
fi
cd lean
lean -DwarningAsError=true -R ../"$d" -o "$out/Entries.olean" ../"$d"/Entries.lean
LEAN_PATH="$out" lean -DwarningAsError=true ../"$d"/Pairing.lean
