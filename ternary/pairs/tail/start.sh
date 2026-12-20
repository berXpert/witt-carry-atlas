set -eu
ulimit -s 131072
for j in reverse_check expand runfast; do g++ -O3 -march=native -std=c++17 $j.cpp -o $j; done
./reverse_check >suffixes.txt 2>checklog
cat checklog
python filter.py >stats
tail -1 stats
./expand <cand >words 2>elog
tail -3 elog
python split.py
