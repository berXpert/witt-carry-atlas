#!/bin/bash
set -eu
cd "$(dirname "$0")"
root=$(cd ../../../.. && pwd)
cache=$(cd "${1:-"$root/lean/.lake"}" && pwd)
tmp=$(mktemp -d)
echo "Scratch build in $tmp"
export LEAN_PATH="$tmp:$cache/build/lib/lean"
for dir in "$cache"/packages/*/.lake/build/lib/lean; do
  export LEAN_PATH="$LEAN_PATH:$dir"
done
cp ../formal8/Shift8.lean ../formal9/Normal9.lean Stabilizer10.lean "$tmp/"
cd "$tmp"
lean +v4.30.0 -o Shift8.olean Shift8.lean
lean +v4.30.0 -o Normal9.olean Normal9.lean
lean +v4.30.0 Stabilizer10.lean
