#!/bin/sh
# Rebuild all three imports from the same checkout before checking the new module.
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
cp "$src/../universalformal/Universal.lean" "$src/../sharpformal/Sharp.lean" "$src/../quotientformal/Quotient.lean" "$src/Interpolation.lean" "$tmp/"
lake env sh -eu -c '
  cd "$1"
  export LEAN_PATH="$1:$LEAN_PATH"
  audit() {
    lean -DwarningAsError=true -o "$1.olean" "$1.lean" > "$1.txt" || {
      cat "$1.txt" >&2
      exit 1
    }
    diff -u "$2/axioms.txt" "$1.txt"
  }
  audit Universal "$2/../universalformal"
  audit Sharp "$2/../sharpformal"
  audit Quotient "$2/../quotientformal"
  audit Interpolation "$2"
  cat Interpolation.txt
' check "$tmp" "$src"
