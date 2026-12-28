#!/bin/bash
set -eu
cd "$(dirname "$0")"
root=$(cd ../../../.. && pwd)
cache=$(cd "${1:-"$root/lean/.lake"}" && pwd)
test -f "$cache/build/lib/lean/WittCarryAtlas/Binomial/Cohom20.olean" || {
  echo 'Build WittCarryAtlas.Binomial.Cohom20 in lean/ first.' >&2
  exit 1
}
tmp=$(mktemp -d)
echo "Scratch build in $tmp"
export LEAN_PATH="$tmp:$cache/build/lib/lean"
for dir in "$cache"/packages/*/.lake/build/lib/lean; do
  export LEAN_PATH="$LEAN_PATH:$dir"
done
cp ../formal2/Dual2.lean ../formal3/Dual3.lean ../formal4/Tail4.lean ../formal4/Tower4.lean Graph5.lean "$tmp/"
cd "$tmp"
lean +v4.30.0 -o Dual2.olean Dual2.lean
lean +v4.30.0 -o Tower4.olean Tower4.lean
lean +v4.30.0 -o Dual3.olean Dual3.lean
lean +v4.30.0 -o Tail4.olean Tail4.lean
lean +v4.30.0 Graph5.lean
