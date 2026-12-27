#!/bin/sh
# Rebuild the archived pair graph, including on Clang with libc++.
set -eu
src=$(cd "$(dirname "$0")/../../../ternary/pairs" && pwd)
scratch=$(mktemp -d /tmp/vela-spectra.XXXXXXXX)
trap 'rm -rf "$scratch"' EXIT
cd "$scratch"
echo "Temporary build directory $scratch"
ulimit -s 65520
mkdir bits
for header in algorithm array cassert fstream iostream map unordered_map vector; do
    echo "#include <$header>"
done >bits/stdc++.h
# Avoid ambiguous lookup of std::visit. Only the local function name changes.
sed 's/visit(/walk(/g' "$src/shadow.cpp" >shadow.cpp
c++ -std=c++17 -O3 -DEX=5 -I. shadow.cpp -o shadow
c++ -std=c++17 -O3 -I. "$src/min.cpp" -o minimize
./shadow 2>log
./minimize shadow243.bin >rebuilt
cmp rebuilt "$src/pairs243.txt"
echo "Byte-for-byte match with pairs243.txt"
