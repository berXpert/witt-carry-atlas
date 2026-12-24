#!/bin/sh
# Rebuild the five manuscript modules in order from this checkout.
set -eu
src=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$src/../../.." && pwd)
project=${LEAN_PROJECT:-"$root/lean"}
cd "$project"
for f in lean-toolchain lake-manifest.json lakefile.toml; do
  cmp "$root/lean/$f" "$f"
done

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cyc="$root/research/cyclotomic"
cp "$cyc/universalformal/Universal.lean" "$cyc/sharpformal/Sharp.lean" \
   "$cyc/quotientformal/Quotient.lean" "$cyc/interpolationformal/Interpolation.lean" \
   "$src/Prefix.lean" "$src/Audit.lean" "$tmp/"

lake env sh -eu -c '
  cd "$1"
  export LEAN_PATH="$1:$LEAN_PATH"
  lean --version
  rebuild() {
    lean -DwarningAsError=true -o "$1.olean" "$1.lean" > "$1.txt" || {
      cat "$1.txt" >&2
      exit 1
    }
    diff -u "$2/axioms.txt" "$1.txt"
    test "$(grep -c "depends on axioms" "$1.txt")" -eq "$3"
    echo "$1 matched $3 axiom reports"
  }
  rebuild Universal "$2/universalformal" 17
  rebuild Sharp "$2/sharpformal" 19
  rebuild Quotient "$2/quotientformal" 36
  rebuild Interpolation "$2/interpolationformal" 39
  rebuild Prefix "$3" 4
  lean -DwarningAsError=true Audit.lean > Audit.txt || {
    cat Audit.txt >&2
    exit 1
  }
  diff -u "$3/declarations.txt" Audit.txt
  cat Audit.txt
' audit "$tmp" "$cyc" "$src"
