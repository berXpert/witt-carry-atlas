#!/bin/sh
set -eu
cd "$(dirname "$0")"
gp=${1:-gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
case ${2:-} in
  "") stop=0 ;;
  --full) stop=1 ;;
  *) exit 1 ;;
esac
for mode in 0 1; do
    { echo "full=$mode;"; cat local.gp; } | "$gp" -fq -s 1024M > "$tmp" 2>&1
    diff -u replay.txt "$tmp"
    if [ "$mode" = "$stop" ]; then break; fi
done
cat "$tmp"
