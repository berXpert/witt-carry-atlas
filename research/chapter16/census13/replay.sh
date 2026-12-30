#!/usr/bin/env bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
T=$(mktemp -d)
trap 'rm -f "$T/scanner.cpp" "$T/target"; rmdir "$T"' EXIT
# Keep the integer ghost routine and its exact slot widths. Extend the
# powers to 3^20 and use unsigned moduli for the length-14 control.
printf '#include <cstdint>\n#include <cstdlib>\n' > "$T/scanner.cpp"
sed -e '/void visit(/,$d' \
    -e 's/int p3\[18\]/unsigned p3[21]/' \
    -e 's/int mod=p3/unsigned mod=p3/' \
    -e 's/unsigned v=s\[j\]\[k\]+mod/uint64_t v=uint64_t(s[j][k])+mod/' \
    "$D/../ancestry/scan.cpp" >> "$T/scanner.cpp"
grep -Fq 'unsigned p3[21]' "$T/scanner.cpp"
grep -Fq 'uint64_t v=' "$T/scanner.cpp"
cat "$D/target.cpp" >> "$T/scanner.cpp"
"${CXX:-c++}" -std=c++17 -O3 "$T/scanner.cpp" -lgmpxx -lgmp -o "$T/target"
"${PYTHON:-python3}" -B "$D/check.py" "${1:?Pass the directory containing atlas1 to atlas13}" "$T/target"
