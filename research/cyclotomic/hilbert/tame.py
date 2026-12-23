"""Tame base valuation with eight scalar residues and two coefficient trits."""

import json
import subprocess
import sys
from pathlib import Path

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("usage: python3 tame.py /path/to/gp (assertions required)")
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base / "local"))
import local as L

L.configure(1)
L.order = 16
F, psi = map(
    json.loads,
    subprocess.check_output(
        [sys.argv[1], "-fq", base / "local" / "torsion.gp"]
    ).splitlines(),
)
s, i = L.s, L.i
h = L.series(F, psi)
f = (3 + 6 * L.A * s**4 - L.A**2 * s**8).a
assert f.degree() == 8 and L.mod == 9
delta = L.add(s, i * s)
args = [s, delta, -i * s, -i * delta, -s, -delta, i * s, i * delta]
num = den = L.R(1)
for z, r in zip(args, [1, -1, 0, -1, -1, 1, 0, 1]):
    if r == 1:
        den *= h.at(z) ** 2
    if r == -1:
        num *= h.at(z) ** 2
assert not num.b and not den.b
assert int(den.a[0]) == 1
w = ((num / den).a - 1) % f
print("W0 - 1 mod 9", [int(w[j]) for j in range(8)])
assert all(w[j] == 0 for j in range(7)) and int(w[7]) in (3, 6)
print("W0 depth 15, cube root depth 7")
