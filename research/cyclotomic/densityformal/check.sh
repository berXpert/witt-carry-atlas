#!/bin/sh
# Build the 13.16 support file outside the checkout, with the repository toolchain.
set -eu
cd lean
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/Pole.*; rmdir "$tmp"' EXIT
p=../research/cyclotomic/poleformal
lean -DwarningAsError=true -R "$p" -o "$tmp/Pole.olean" "$p/Pole.lean" > "$tmp/Pole.log" || {
  cat "$tmp/Pole.log"
  exit 1
}
LEAN_PATH="$tmp" lean -DwarningAsError=true ../research/cyclotomic/densityformal/Density.lean
