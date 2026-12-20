#!/bin/bash
set -euo pipefail
ulimit -s 200000
g++ -O3 -std=c++17 min.cpp -o reduce
for k in 3 4 5; do
    g++ -O3 -march=native -std=c++17 -DEX=$k shadow.cpp -o calculate
    ./calculate
    K=$((3**k))
    ./reduce shadow$K.bin >new$K.txt
    cmp new$K.txt pairs$K.txt
done
g++ -O3 -std=c++17 -DEX=4 pair.cpp -o traditional
./traditional
./reduce graph81.bin >old81
cmp old81 pairs81.txt
g++ -O3 -std=c++17 smalltail.cpp -o smalltail
./smalltail >shape-check.txt
python3 smalltail.py
(
 cd seven
 bash start.sh
 ./runfast <words >aa0 2>al0
 python3 gather.py
 python3 check.py
)
python3 atlas.py
python3 orders.py
python3 audit.py
python3 ghost.py
