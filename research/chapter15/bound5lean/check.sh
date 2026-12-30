#!/bin/sh
set -eu
d=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
trap 'rm -f "$out"/*.olean "$out"/audit.txt "$out"/expected.txt "$out"/comparison.txt; rmdir "$out"' EXIT
cd "$d/../../../lean"
export LEAN_PATH="$out"
compile() {
  lean -DwarningAsError=true -R "$1" -o "$out/$2.olean" "$1/$2.lean"
}
compile "$d/../cartierlean" Cartier
for module in Bounds Ranges Formula Recovery
do
  compile "$d/../rangeslean" "$module"
done
compile "$d/../incrementslean" Increment
for module in Convolution Division Models Alignment Even Contact
do
  compile "$d/../unitslean" "$module"
done
for module in Stops Triple Degrees Maximum Joint Window
do
  compile "$d" "$module"
done
lean -DwarningAsError=true "$d/Audit.lean" > "$out/audit.txt"
diff -u "$d/audit.txt" "$out/audit.txt"
cat "$out/audit.txt"
lean -DwarningAsError=true --run "$d/Compare.lean" > "$out/comparison.txt"
awk 'NR > 1 {print $1, $2, $3, $4}' "$d/../terminal4/predictions.txt" > "$out/expected.txt"
diff -u "$out/expected.txt" "$out/comparison.txt"
echo "Sign contact degrees match all 78 predicted rows through level 13."
