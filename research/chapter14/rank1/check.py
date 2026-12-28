"""Audit the retention transcript after its GP factor and minor checks."""
from ast import literal_eval
from fractions import Fraction
from pathlib import Path
from collections import defaultdict

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

rows = (Path(__file__).resolve().parents[2] / "signed/retention/replay.txt").read_text().splitlines()[2:]
fibres = defaultdict(list)
data = {}
assert len(rows) == 12
for i, row in enumerate(rows, 1):
    k, ell, root, s0, w, primes, rank, weight = literal_eval(row)
    D = 6 * ell
    s = s0 + Fraction(D**2 * w**2, 1 + D * w**2)
    assert k == i and ell in primes and (ell - 1) % 3**(k + 1) == 0
    assert rank == len(primes) and rank % 2 == 0 and weight >= 3**k
    # GP certifies g = rank + 2 and computes the weight over all g primes.
    fibres[s].append(k)
    payload = row.split(",", 1)[1]
    assert data.setdefault(s, payload) == payload

assert len(fibres) == 10
assert [v for v in fibres.values() if len(v) > 1] == [[2, 3], [10, 11]]
assert weight == 1594328
print("12 rows, 10 rational parameters, repeats (2,3) and (10,11), final weight 1594328")
