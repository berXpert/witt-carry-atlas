#!/bin/bash
set -eu
cd "$(dirname "$0")"
clang++ -std=c++17 -O3 -fobjc-arc -framework Metal -framework Foundation -framework CoreGraphics -framework CoreText main.mm -o atlas
