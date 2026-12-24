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
"$gp" -fq "$d/cutoff.gp" > "$tmp/actual" 2>&1
diff -u "$d/cutoff.txt" "$tmp/actual"
echo "Cubic 3-descent on E34 and E323 and four cutoff checks passed."
