"""Rational sieve margins and exact order filters on formal and archived data."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

c = Q(43, 10)
assert c * Q(957, 1000) > 2 * Q(2044, 1000)
assert c + Q(81, 10)*Q(20, 19) < 13
assert c + Q(81, 20)*Q(20, 19) < 9
assert 4 < c and Q(799, 100) > 4*Q(1881, 1000)
assert 5 - Q(799, 100)/Q(1881, 1000) < 1
assert Q(799, 100) > 6 and 5*1881 > 8000
for k in range(11):
    a = (k+2)//2
    b = k+2-a
    # Formal log sizes only, distinct factors may be perturbed.
    cost = sum(max(0, r-Q(799, 100)/Q(1881, 1000)) for r in (a, b))
    assert cost < c
    assert ((k-4) % 7 == 0) == (k == 4)
assert all(any(k != 4 and (k-4) % q == 0 for k in range(11)) for q in range(1, 7))


def check(e, f):
    d = sum(x-1 for x in e+f)
    k = len(e+f)-2
    assert 0 <= k <= 10 and sum(e+f) <= 12
    assert (k == 4) == (sum(e+f) == 6+d) == ((sum(e+f)-d-6) % 7 == 0)
    return k


def profiles():
    for a, b, c3, d in product(range(12), range(3), range(2), range(2)):
        if 2*b+3*c3+4*d <= 4 and a+b+d:
            yield [1]*a+[2]*b+[3]*c3+[4]*d


counts = Counter()
for e, f in product(profiles(), repeat=2):
    if sum(e+f) <= 12 and check(e, f) == 4:
        counts['basic'] += 1
        if all(sum(x for x in row if x > 1) < 4 for row in (e, f)):
            counts['refined'] += 1
            if 3 not in e+f and [2] not in (e, f):
                counts['clean'] += 1
print("formal order-four profiles", dict(counts))
assert counts['clean'] == 16
chapter = Path(__file__).resolve().parents[1]
for panel, expected in [(23, (847, 188)), (24, (848, 190))]:
    splits, residues = Counter(), Counter()
    for line in (chapter / f"family{panel}/panel.txt").read_text().splitlines():
        row = literal_eval(line)
        if len(row) != 14:
            continue
        a, b, k, _, _, ps, e, qs, f = row[5:]
        assert len(set(ps+qs)) == len(ps+qs)
        e = [i for p, i in zip(ps, e) if p not in row[3]]
        f = [i for p, i in zip(qs, f) if p not in row[3]]
        assert (len(e), len(f), check(e, f)) == (a, b, k)
        residues[(sum(e+f)-sum(x-1 for x in e+f)-6) % 7] += 1
        if k == 4:
            splits[a, b] += 1
    assert (sum(residues.values()), residues[0]) == expected
    print(panel, sorted(splits.items()), "residue histogram", [residues[i] for i in range(7)])
