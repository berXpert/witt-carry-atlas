#!/bin/sh
# Rebuild the previous module locally to check this exact import.
set -eu
src=$(cd "$(dirname "$0")" && pwd)
project=${LEAN_PROJECT:-$src/../../../lean}
cd "$project"
for f in lean-toolchain lake-manifest.json lakefile.toml
do
  cmp "$f" "$src/../../../lean/$f"
done

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp "$src/../universalformal/Universal.lean" "$src/Sharp.lean" "$tmp/"
lake env sh -eu -c '
  cd "$1"
  lean -DwarningAsError=true -o Universal.olean Universal.lean > base.txt || {
    cat base.txt >&2
    exit 1
  }
  diff -u "$2/../universalformal/axioms.txt" base.txt
  LEAN_PATH="$1:$LEAN_PATH" lean -DwarningAsError=true Sharp.lean > audit.txt || {
    cat audit.txt >&2
    exit 1
  }
  diff -u "$2/axioms.txt" audit.txt
  cat audit.txt
' check "$tmp" "$src"
