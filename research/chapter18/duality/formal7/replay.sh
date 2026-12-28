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
cp ../formal6/Step6.lean Matrix7.lean "$tmp/"
cd "$tmp"
lean +v4.30.0 -o Step6.olean Step6.lean
lean +v4.30.0 Matrix7.lean
