#!/bin/sh
set -eu
d=../research/chapter14/formal23
prev=../research/chapter14/formal22
out=$(mktemp -d)
trap 'rm -f "$out/Tail.olean"; rmdir "$out"' EXIT
cd lean
export LEAN_PATH="$out"
lean -DwarningAsError=true -R "$prev" -o "$out/Tail.olean" "$prev/Tail.lean"
lean -DwarningAsError=true "$d/Deletion.lean"
lean -DwarningAsError=true "$d/Lines.lean"
