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
cp ../formal2/Dual2.lean Dual3.lean "$tmp/"
cd "$tmp"
lean +v4.30.0 -o Dual2.olean Dual2.lean
lean +v4.30.0 Dual3.lean
