#!/bin/sh
set -eu
cd "$(dirname "$0")/../../../lean"
out=$(mktemp -d)
trap 'rm -f "$out/Projection.olean"; rmdir "$out"' EXIT
lean -DwarningAsError=true -R ../research/chapter14/formal3 \
  -o "$out/Projection.olean" ../research/chapter14/formal3/Projection.lean
LEAN_PATH="$out" lean -DwarningAsError=true ../research/chapter14/formal4/Failure.lean
