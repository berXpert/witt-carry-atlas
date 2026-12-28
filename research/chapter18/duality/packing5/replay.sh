#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
root=$(cd ../../../.. && pwd)
cache=$(cd "${1:-"$root/lean/.lake"}" && pwd)
tmp=$(mktemp -d)
echo "Lean scratch directory $tmp"
export LEAN_PATH="$tmp"
for dir in "$cache"/packages/*/.lake/build/lib/lean; do
  export LEAN_PATH="$LEAN_PATH:$dir"
done
cp ../witness4/Witness.lean Packing5.lean "$tmp/"
cd "$tmp"
lean +v4.30.0 -o Witness.olean Witness.lean
lean +v4.30.0 Packing5.lean | tee audit.txt
test "$(grep -c "^'Packing\." audit.txt)" -eq 14
test "$(grep -Fc 'depends on axioms: [propext, Classical.choice, Quot.sound]' audit.txt)" -eq 14
