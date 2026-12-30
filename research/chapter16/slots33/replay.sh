#!/usr/bin/env bash
# Full regeneration on macOS with Homebrew GMP. Run with Bash.
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
root=$(dirname "$src")
out=$(mktemp -d)
echo "Scratch output $out"
cd "$out"
sed '/^    void end(/,$d' "$root/balanced28/scan.cpp" > core28.h
echo '};' >> core28.h
flags=(-O3 -std=c++17 -I. -I"$root/cuts31" -I"$root/balanced28" -I/opt/homebrew/include -L/opt/homebrew/lib)
clang++ "${flags[@]}" -march=native -DQUICK_SQUARE "$src/scan.cpp" -lgmpxx -lgmp -framework Accelerate -o scan
clang++ "${flags[@]}" -DEXACT "$src/scan.cpp" -lgmpxx -lgmp -o exact
./exact 8 0 2187 > exact8

# Increase the limit and widen the byte reconstruction before reducing mod 3^(n+2).
sed 's/n<=11/n<=13/;s/256\*g\[i\]/256LL*g[i]/' "$root/opposite32/sample.cpp" > spot.cpp
clang++ "${flags[@]}" spot.cpp -lgmp -o spot
for n in 12 13; do ./spot "$n"; done > spot.txt
diff -u "$src/spot.txt" spot.txt

python3 -B "$src/batches.py" ./scan data 8 5 6 7 8 9 10 11 12 13
cmp exact8 data/raw8
python3 -B "$src/extract.py" . data | diff -u "$src/extract.txt" -
echo 'Tables agree.'
