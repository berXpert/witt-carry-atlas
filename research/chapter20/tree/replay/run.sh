#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
for f in small detector unit unit1 limits; do
  g++ -std=c++17 -O3 "$f.cpp" -lgmpxx -lgmp -o "$tmp/$f"
done
python3 ringcheck.py
python3 checkswitch.py
python3 discr.py
python3 bound.py
cert="$PWD/certify.py"
(cd "$tmp" && python3 "$cert")
cmp "$tmp/certified.csv" certified.csv
node pagecheck.js ../35-inside-35.html
"$tmp/detector"
for a in 0 1; do
  "$tmp/unit" 122112211 35 "$a" 7 5000 1
  "$tmp/unit1" 1221122111122 35 "$a" 7 36900 1
done
"$tmp/limits"
"$tmp/small" > "$tmp/smalllog"
echo "5f18ca605dd5bb594c16fe06bc05704900aedcec547ec2ef5760b284b8a8d502  $tmp/smalllog" | sha256sum -c -
python3 check_graph.py
python3 maskcert.py > "$tmp/masks"
cmp newmasklog "$tmp/masks"
if [[ ${1:-} == full ]]; then
  g++ -std=c++17 -O3 -fopenmp long.cpp -lgmpxx -lgmp -o "$tmp/long"
  "$tmp/long" 11 4 4 16 22 5 7 35 > "$tmp/five11"
  "$tmp/long" 11 7 730 947 > "$tmp/parents11"
  python3 agree.py "$tmp/five11" "$tmp/parents11"
  "$tmp/long" 13 7 737 > "$tmp/d13"
  echo "b9efaac2cda5b784eb677f1669b12d2ffb8b8283b1b1386dee591b028f479d73  $tmp/d13" | sha256sum -c -
  python3 - "$tmp/d13" <<'PY'
import sys
with open(sys.argv[1]) as f:
    for i,line in enumerate(f,1):
        _,d,e=line.split()
        assert 4*int(d)==5*int(e)>0
assert i==2391484
PY
fi
