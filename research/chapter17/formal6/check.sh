#!/usr/bin/env bash
# Run from repository root. Optional argument locates Shift17.lean during review.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
mkdir -p "$T/WittCarryAtlas"
cp lean/WittCarryAtlas/{Checksum17,Fourth17}.lean "$T/WittCarryAtlas/"
cp "${1:-lean/WittCarryAtlas}/Shift17.lean" "$T/WittCarryAtlas/"
K="$T/WittCarryAtlas/Shift17.lean"
awk '/^theorem / {print "#print axioms WittCarryAtlas.Shift17." $2}' "$K" >> "$T/queries"
cat "$T/queries" >> "$K"
(
    cd lean
    export LEAN_PATH="$T"
    for M in Checksum17 Fourth17; do
        lean -DwarningAsError=true --root="$T" -o "$T/WittCarryAtlas/$M.olean" "$T/WittCarryAtlas/$M.lean"
    done
    lean -DwarningAsError=true --root="$T" "$K" > "$T/audit"
)
diff -u "$D/axioms.txt" "$T/audit"
