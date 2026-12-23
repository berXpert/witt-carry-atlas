#!/bin/sh
# Compile the 13.16 support module in a fresh directory.
set -eu
cd lean
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/Pole.*; rmdir "$tmp"' EXIT
p=../research/cyclotomic/poleformal
lean -DwarningAsError=true -R "$p" -o "$tmp/Pole.olean" "$p/Pole.lean" > "$tmp/Pole.log" || {
  cat "$tmp/Pole.log"
  exit 1
}
LEAN_PATH="$tmp" lean -DwarningAsError=true ../research/cyclotomic/degreeformal/Degree.lean
