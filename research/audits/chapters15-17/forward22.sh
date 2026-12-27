#!/usr/bin/env bash
# Two 16-digit ghost seeds. Compare actual responses after three pair updates.
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd)
D="$R/../../chapter17"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
sed 's/p3\[18\]/p3[20]/' "$D/../chapter16/ancestry/scan.cpp" > "$T/wider.cpp"
sed -e 's!../../chapter16/ancestry/scan.cpp!wider.cpp!' \
    -e 's/n==14/n==16/' -e 's/j<18/j<20/' \
    -e 's/{"120","210"}/{"1201112122112211","2101112122112211"}/' \
    "$D/localization/seed.cpp" > "$T/selected.cpp"
grep -Fq 'p3[20]' "$T/wider.cpp"
grep -Fq '1201112122112211' "$T/selected.cpp"
c++ -O3 -std=c++17 "$T/selected.cpp" -lgmpxx -lgmp -o "$T/selected"
"$T/selected" 16 > "$T/s16"
python3 -B - "$D" "$T" <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "last"))
from select_stems import beta, lift, seeds


def extend(a, b, tail):
    d, h = 5832, 11664
    for i in (0, 2, 4):
        a, b = lift(a, b, d, h, int(tail[i]), int(tail[i+1]))
        d, h = 3*d, d+h
    assert d+h == 244944
    return a


seen = set()
for w, a, b in seeds(Path(sys.argv[2]), 16):
    assert (beta(w+"211211"), beta(w+"221121")) == (0, 2)
    u, v = extend(a, b, "211211"), extend(a, b, "221121")
    changes = [(k, (u.get(k, 0)-v.get(k, 0)) % 3)
               for k in sorted(u.keys() | v.keys()) if u.get(k) != v.get(k)]
    print(w, changes[:5])
    expected = ([(236196, 1), (242010, 1), (242016, 1), (242022, 1), (242024, 2)]
                if w.startswith("120") else
                [(236196, 1), (240570, 2), (242010, 2), (242016, 1), (242022, 1)])
    assert changes[:5] == expected
    seen.add(w)
assert seen == {"1201112122112211", "2101112122112211"}
PY
