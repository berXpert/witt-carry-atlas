#!/bin/sh
set -eu
cd lean
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/Pole.* "$tmp"/Degree.*; rmdir "$tmp"' EXIT
export LEAN_PATH="$tmp"
for pair in poleformal/Pole degreeformal/Degree; do
  d=../research/cyclotomic/${pair%/*}
  name=${pair#*/}
  lean -DwarningAsError=true -R "$d" -o "$tmp/$name.olean" "$d/$name.lean" > "$tmp/$name.log" || {
    cat "$tmp/$name.log"
    exit 1
  }
done
lean -DwarningAsError=true ../research/cyclotomic/annihilator/Annihilator.lean
