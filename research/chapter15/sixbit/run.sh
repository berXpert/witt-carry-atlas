#!/bin/sh
set -eu
export LC_ALL=C
python3 generate.py
python3 verify.py >new-verification.txt
cmp verification.txt new-verification.txt
python3 windows.py
python3 audit.py
python3 exception.py
python3 stats.py
python3 probes.py
g++ -std=c++17 -O3 -march=native -fopenmp replay.cpp -o replay
python3 controls.py ./replay
./replay <matrix.txt >raw.txt
sort -n raw.txt >new-certificate.txt
cmp certificate.txt new-certificate.txt
echo 'All checks passed'
