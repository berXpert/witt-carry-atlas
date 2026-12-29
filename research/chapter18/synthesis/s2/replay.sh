#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ $# == 0 ]]; then
    (cd ../../contact-class && python3 -B k6/rows.py "$tmp/krows" | diff -u k6/rows.txt -)
    c++ -O3 -std=c++17 -pthread -I../../../../exploration ../../duality/orbit6/rows.cpp \
        $(pkg-config --cflags --libs gmp) -o "$tmp/parents"
    "$tmp/parents" > "$tmp/data"
    set -- "$tmp/krows" "$tmp/data"
fi
if [[ $# != 2 ]]; then
    echo 'Expected either no arguments or absolute paths to K6 rows and D6 rows' >&2
    exit 2
fi
c++ -O3 -std=c++17 -Wall -Wextra forward.cpp -o "$tmp/forward"
python3 -B quotient.py "$1" > "$tmp/results"
python3 -B capacity.py "$2" >> "$tmp/results"
"$tmp/forward" >> "$tmp/results"
diff -u expected.txt "$tmp/results"
echo 'S2 verified'
