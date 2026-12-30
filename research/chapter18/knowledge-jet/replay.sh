#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 ../contact38/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B replay.py "$tmp/ghost" | diff -u replay.txt -
