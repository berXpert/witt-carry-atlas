#!/bin/sh
set -eu
d=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
trap 'rm -f "$out"/*.olean "$out"/audit.txt; rmdir "$out"' EXIT
cd "$d/../../../lean"
export LEAN_PATH="$out"
lean -DwarningAsError=true -R "$d/../cartierlean" -o "$out/Cartier.olean" "$d/../cartierlean/Cartier.lean"
for module in Convolution Division Models Alignment Even Contact
do
  lean -DwarningAsError=true -R "$d" -o "$out/$module.olean" "$d/$module.lean"
done
lean -DwarningAsError=true "$d/Audit.lean" > "$out/audit.txt"
diff -u "$d/audit.txt" "$out/audit.txt"
cat "$out/audit.txt"
