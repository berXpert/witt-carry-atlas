#!/usr/bin/env bash
set -euo pipefail
D=research/chapter17/formal
A=lean/WittCarryAtlas
python3 "$D/link.py" "$A/Endpoints17.lean" "$D/../twelve/witnesses.tsv"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
for mod in Seed17 Endpoints17; do
    cp "$A/$mod.lean" "$T/$mod.lean"
    awk -v mod="$mod" '/^theorem / { print "#print axioms WittCarryAtlas." mod "." $2 }' "$A/$mod.lean" >>"$T/$mod.lean"
    (cd lean && lean -DwarningAsError=true "$T/$mod.lean") >>"$T/audit"
done
diff -u "$D/axioms.txt" "$T/audit"
