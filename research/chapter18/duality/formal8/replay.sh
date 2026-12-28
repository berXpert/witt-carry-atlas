#!/bin/bash
set -eu
cd "$(dirname "$0")"
root=$(cd ../../../.. && pwd)
cache=$(cd "${1:-"$root/lean/.lake"}" && pwd)
export LEAN_PATH="$cache/build/lib/lean"
for dir in "$cache"/packages/*/.lake/build/lib/lean; do
  export LEAN_PATH="$LEAN_PATH:$dir"
done
lean +v4.30.0 Shift8.lean
