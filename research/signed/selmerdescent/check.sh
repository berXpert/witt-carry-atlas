#!/bin/sh
set -eu
gp=${1:-gp}
d=research/signed/selmerdescent
tmp=$(mktemp -d)
trap 'rm -f "$tmp/actual" "$tmp/expected"; rmdir "$tmp"' EXIT
case ${2:-} in
  "") export CERTIFY_14_DESCENT=no
      grep -v ' certified$' "$d/replay.txt" > "$tmp/expected" ;;
  --full) export CERTIFY_14_DESCENT=yes
      cat "$d/replay.txt" > "$tmp/expected" ;;
  *) exit 1 ;;
esac
for name in eight layer points; do
  "$gp" -fq -s 1024M "$d/$name.gp" >> "$tmp/actual" 2>&1
done
diff -u "$tmp/expected" "$tmp/actual"
echo "Arithmetic 3-descent checks passed on E34 and E323."
