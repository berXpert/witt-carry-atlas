#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rows=${1:-$tmp/rows}
if [[ $# == 0 ]]; then
    python3 -B k6/rows.py "$rows" | diff -u k6/rows.txt -
fi
c++ -O3 -std=c++17 k9/silent.cpp -o "$tmp/silent"
"$tmp/silent" > "$tmp/strings"
sed '/^int main/,$d' k6/stops.cpp > "$tmp/pair.hpp"
run() { python3 -B k10/build23.py "$1" "$rows" "$tmp/strings" "${@:2}"; }
hit() {
    sed "s/deep?972:324/deep?$1:324/;s/deep?2187:729/deep?$2:729/;s/direct?8:deep?10:12/direct?10:deep?$3:14/;s/m==59049/m==177147/" k8/hit.cpp > "$tmp/hit.cpp"
    c++ -O3 -std=c++17 "$tmp/hit.cpp" -o "$tmp/hit"
}
hit 972 2187 12
if [[ $# -ge 2 ]]; then
    cp "$2" "$tmp/low"
else
    run first "$tmp/hit" "$tmp/low"
fi
cut -c1-11 "$tmp/strings" | LC_ALL=C sort -u > "$tmp/p11"
layer() {
    local n=$1 m=$2 N=$((8*$2)) h=$((4*$2))
    sed "s/z<=967/z<=1/;s/|| z==967/|| z==1/;s/1944, L=14/$N, L=$3/;s/S=729/S=$((3*m))/;s/i=486;i<1458/i=$((2*m));i<$((6*m))/;s/i=972/i=$h/" ../duality/orbit7/machine.cpp > "$tmp/machine.cpp"
    c++ -O3 -std=c++17 -pthread -I../../../exploration "$tmp/machine.cpp" $(pkg-config --cflags --libs gmp) -o "$tmp/machine"
    "$tmp/machine" < "$tmp/p$n" > "$tmp/data"
    run "$n" "$tmp/hit" "$tmp/data" "$tmp/exact" > "$tmp/p$((n+2))"
}
layer 11 243 14
hit 2916 6561 10
layer 13 729 16
hit 8748 13122 8
layer 15 2187 18
run report "$tmp/low" "$tmp/exact" "$tmp/table" | diff -u k10/results.txt -
cmp "$tmp/table" k10/table.json
python3 -B k10/check.py "$rows"
python3 -B k10/rotation.py | diff -u k10/rotation.txt -
echo 'K10 verified'
