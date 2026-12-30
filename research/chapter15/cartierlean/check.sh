#!/bin/sh
set -eu
d=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
trap 'rm -f "$out/Cartier.olean" "$out/audit.txt"; rmdir "$out"' EXIT
cd "$d/../../../lean"
export LEAN_PATH="$out"
lean -DwarningAsError=true -R "$d" -o "$out/Cartier.olean" "$d/Cartier.lean"
lean -DwarningAsError=true "$d/Audit.lean" > "$out/audit.txt"
diff -u "$d/audit.txt" "$out/audit.txt"
cat "$out/audit.txt"
