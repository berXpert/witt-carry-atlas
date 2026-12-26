#!/usr/bin/env bash
# Run from repository root, optionally specifying the directory of the two modules.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
A=${1:-lean/WittCarryAtlas}
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
for mod in Directions17 Memory17; do
    cp "$A/$mod.lean" "$T/$mod.lean"
    awk -v mod="$mod" '/^theorem / { print "#print axioms WittCarryAtlas." mod "." $2 }' "$A/$mod.lean" >>"$T/$mod.lean"
    (cd lean && lean -DwarningAsError=true "$T/$mod.lean") >>"$T/audit"
done
diff -u "$D/axioms.txt" "$T/audit"
