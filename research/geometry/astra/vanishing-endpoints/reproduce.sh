#!/bin/bash
# Run from this directory with a fresh scratch directory as argument.
set -euo pipefail
D=${1:?provide a fresh scratch directory}
mkdir -p "$D"
D=$(cd "$D" && pwd)
P=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1
source_file=../two-run-excess/direct.cpp
"$P" widen.py "$source_file" > "$D/wide.cpp"
here=$PWD
(cd "$D" && "$P" "$here/extra.py") > "$D/extra.cpp"
compile() {
    c++ -O3 -std=c++17 -Wall -Wextra -I"$D" "$1" $(pkg-config --cflags --libs gmp) -o "$D/$2"
}
compile "$source_file" ghost
compile "$D/wide.cpp" wide
compile "$D/extra.cpp" extra
compile seed.cpp seed
compile frontier.cpp frontier
ones() {
    printf '%0*d' "$1" 0 | tr 0 1
}
"$P" scalars.py > "$D/checks.txt"
for h in 2 3 4 5; do
    j=$((3*h-1))
    s=$((3**(j-1)))
    "$D/wide" "$(ones $((2*j)))" 0 $((8*s)) > "$D/start$j"
    "$D/seed" "$h" "$D/start$j" > "$D/seed$h"
done
"$P" track.py "$D" "$D/ghost" "${2:-}" > "$D/track.txt"
cmp track.txt "$D/track.txt"
for h in 1 2 3 4; do
    "$D/ghost" "$(ones $((6*h+2)))" 0 $((6*3**(3*h))) | tail -c 2 > "$D/b$h"
done
for h in 2 3 4 5; do
    j=$((3*h-1))
    "$D/extra" "$(ones $((2*j)))" 0 $((14*3**(j-1))) > "$D/long$j"
    "$D/frontier" "$h" "$D/long$j" "$D/seed$h" > "$D/front$h"
    if ((h<5)); then cmp "$D/b$h" "$D/front$h"; fi
done
cp "$D/front5" "$D/b5"
"$P" classify.py "$D" "$D/ghost" 5 >> "$D/checks.txt"
cmp checks.txt "$D/checks.txt"
