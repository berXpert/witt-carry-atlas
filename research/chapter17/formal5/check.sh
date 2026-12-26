#!/usr/bin/env bash
# Run from repository root. Optional argument locates Fourth17.lean during review.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
mkdir -p "$T/WittCarryAtlas"
cp lean/WittCarryAtlas/Checksum17.lean "$T/WittCarryAtlas/"
cp "${1:-lean/WittCarryAtlas}/Fourth17.lean" "$T/WittCarryAtlas/"
K="$T/WittCarryAtlas/Fourth17.lean"
awk '/^theorem / {print "#print axioms WittCarryAtlas.Fourth17." $2}' "$K" >> "$T/queries"
cat "$T/queries" >> "$K"
(
    cd lean
    export LEAN_PATH="$T"
    lean -DwarningAsError=true --root="$T" -o "$T/WittCarryAtlas/Checksum17.olean" "$T/WittCarryAtlas/Checksum17.lean"
    lean -DwarningAsError=true --root="$T" "$K" > "$T/audit"
)
diff -u "$D/axioms.txt" "$T/audit"
