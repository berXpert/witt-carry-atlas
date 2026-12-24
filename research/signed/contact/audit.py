"""Compare exact high-layer jets with all eight rows needing more than two trits."""
from ast import literal_eval
from collections import Counter
from pathlib import Path
import sys

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base.parent / "quartic"))
from readout import records, valuation


def main():
    rows = records()
    assert len(rows) == 38
    assert Counter(valuation(r[8]) for r in rows) == {0: 19, 1: 11, 2: 5, 3: 2, 4: 1}
    jets = [literal_eval(line) for line in (base / "jets.txt").read_text().splitlines()]
    assert sorted(r[0] for r in jets) == sorted(r[0] for r in rows if not r[8] % 9)
    for d, m, (a, c), (b, e), q in jets:
        row, = [r for r in rows if r[0] == d]
        assert m == 3 ** (valuation(q) + 1)
        assert [a, b, c, e] == [x % m for x in row[3] + row[6]]
        assert q == (c*b-e*a) % m == row[8] % m
        if d == 323:
            # C+ = W(W+3)^2 U, C- = W(W+3) V. Leading units at zero.
            u, v = a // 9, b // 3
            assert a == 9*u and b == 3*v and u % 3 == v % 3 == 2
            assert c % 9 == 6*u % 9 and e % 3 == v % 3
            assert q == 9*(u*v % 3)
            rp, rm = row[4]
            assert (valuation(rp), valuation(rm)) == (2, 1)
            assert (row[3][0]*rm-row[3][1]*rp) % 729 == 0
    print("Eight higher-precision quartics checked against the 38-row comparison.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
