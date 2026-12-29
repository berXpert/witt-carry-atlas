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
cp ../formal6/Step6.lean ../formal7/Matrix7.lean ../formal8/Shift8.lean ../formal9/Normal9.lean ../formal10/Stabilizer10.lean ../formal11/Group11.lean ../formal12/Window12.lean Count13.lean "$tmp/"
cd "$tmp"
for m in Step6 Shift8 Matrix7 Normal9 Stabilizer10; do
 lean +v4.30.0 -o "$m.olean" "$m.lean"
done
lean +v4.30.0 -o Group11.olean Group11.lean
lean +v4.30.0 -o Window12.olean Window12.lean
lean +v4.30.0 -DwarningAsError=true Count13.lean
