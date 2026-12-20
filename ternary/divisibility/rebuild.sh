#!/bin/bash
set -eu
ulimit -s 200000
g++ -std=c++17 -O3 -DEX=5 shadow.cpp -o shadow
g++ -std=c++17 -O3 min.cpp -o reduce
./shadow
./reduce shadow243.bin > rebuilt.txt
cmp pairs243.txt rebuilt.txt
python3 audit.py
