#!/bin/sh
set -eu
d=research/chapter14/family30
t=$(mktemp -d)
trap 'rm -f "$t/switch" "$t/pair"; rmdir "$t"' EXIT
python3 -B "$d/switch.py" > "$t/switch"
diff -u "$d/switch.txt" "$t/switch"
python3 -B "$d/pair.py" > "$t/pair"
python3 -B "$d/pair.py" 24000 >> "$t/pair"
diff -u "$d/pair.txt" "$t/pair"
cat "$t/switch" "$t/pair"
