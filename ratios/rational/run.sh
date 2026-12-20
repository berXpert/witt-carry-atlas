#!/bin/sh
set -eu
python make_certificate.py
python verify_certificate.py
python sample.py
python endpoint.py
python first.py
python bridge.py
python endings.py
python tests.py
g++ -std=c++17 -O3 direct.cpp -lgmpxx -lgmp -o direct
./direct <short.txt >short-output.txt
diff -u short.txt short-output.txt
./direct <cases.txt >results.txt
diff -u cases.txt results.txt
echo 'All checks passed.'
