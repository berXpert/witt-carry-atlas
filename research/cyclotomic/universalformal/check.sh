#!/bin/sh
set -eu
src=$(cd "$(dirname "$0")" && pwd)
cd "${LEAN_PROJECT:-$src/../../../lean}"
for f in lean-toolchain lake-manifest.json lakefile.toml
do
  cmp "$f" "$src/../../../lean/$f"
done
audit=$(mktemp)
trap 'rm -f "$audit"' EXIT
if ! lake env lean -DwarningAsError=true "$src/Universal.lean" > "$audit"
then
  cat "$audit" >&2
  exit 1
fi
diff -u "$src/axioms.txt" "$audit"
cat "$audit"
