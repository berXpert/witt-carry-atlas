#!/bin/sh
# From the repository root, pass the gp executable as an optional argument.
set -eu
d=research/signed/formal
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M "$d/slices.gp" > "$out" 2>&1
diff -u "$d/replay.txt" "$out"
(cd lean && lean -DwarningAsError=true "../$d/Signed.lean")
