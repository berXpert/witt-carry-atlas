#!/bin/sh
# Run from the repository root. Reuse saved driver output when available.
set -eu
d=research/chapter15/census13
if [ "$#" -gt 1 ]; then
  echo "usage: sh $d/replay.sh [raw-directory]" >&2
  exit 2
fi
out=$(mktemp -d)
raw=${1:-$out}
echo "Replay output in $out" >&2
if [ "$#" = 0 ]; then
  sed "s/8'600'000/12'754'584/" research/geometry/astra/two-run-excess/direct.cpp > "$out/direct13.cpp"
  c++ -O3 -std=c++17 "$out/direct13.cpp" $(pkg-config --cflags --libs gmp) -o "$out/direct13"
  python3 -B - "$out" <<'GENERATE'
from pathlib import Path
import subprocess
import sys

out = Path(sys.argv[1])
for h in range(1, 13):
    print(f'Generating k=13, h={h}', file=sys.stderr, flush=True)
    w = '1'*(2*h)+'2'+'1'*(26-2*h)+'2'
    with (out/f'k13h{h}').open('wb') as f:
        subprocess.run([out/'direct13', w, '1', '12754584'], stdout=f, check=True)
GENERATE
fi
python3 -B "$d/check.py" --raw "$raw" > "$out/rows.txt"
diff -u "$d/rows.txt" "$out/rows.txt"
python3 -B "$d/contacts.py" --level 13 --raw "$raw" > "$out/contacts.txt"
diff -u "$d/contacts.txt" "$out/contacts.txt"
c++ -O3 -std=c++17 "$d/divide.cpp" -o "$out/divide"
"$out/divide" "$raw" 13 > "$out/divided.txt"
awk 'NR>1 {print $1,$2,$3,$4}' "$out/contacts.txt" > "$out/measured.txt"
diff -u "$out/measured.txt" "$out/divided.txt"
