#!/bin/sh
set -eu
d=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
trap 'rm -f "$out"/Cartier.olean "$out"/Bounds.olean "$out"/Ranges.olean "$out"/Formula.olean "$out"/Recovery.olean "$out"/audit.txt "$out"/values.txt; rmdir "$out"' EXIT
cd "$d/../../../lean"
export LEAN_PATH="$out"
compile() {
  lean -DwarningAsError=true -R "$1" -o "$out/$2.olean" "$1/$2.lean"
}
compile "$d/../cartierlean" Cartier
for module in Bounds Ranges Formula Recovery
do
  compile "$d" "$module"
done
lean -DwarningAsError=true "$d/Audit.lean" > "$out/audit.txt"
diff -u "$d/audit.txt" "$out/audit.txt"
cat "$out/audit.txt"
lean -DwarningAsError=true --run "$d/Compare.lean" > "$out/values.txt"
python3 -B "$d/compare.py" < "$out/values.txt"
