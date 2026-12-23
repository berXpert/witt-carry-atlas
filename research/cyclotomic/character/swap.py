"""Compute the swapped cubic Hilbert table and compare all entries by equivariance."""

from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from vanishing.check import L, i, s, cut, factors, symbol, orbit


def audit(gp):
    p, q = orbit.orbit(orbit.data(gp)[0])
    h = factors(orbit.odd_series(L, p, q))
    c = 4*i  # 4^2 = 34 mod 9, 4 = 1 mod 3

    def unit(z):
        return factors((1 + c*z)/(1 - c*z))

    den = symbol(factors(L.miller()), unit(s))
    assert den
    pts = [L.R(0), s]
    for _ in range(7):
        pts.append(cut(L.add(pts[-1], s)))
    lines = (base / "vanishing/replay.txt").read_text().splitlines()
    rows = [line.split() for line in lines[2:11]]
    blocks = [0, 0, 0]
    count = 0
    for x in range(9):
        for y in range(9):
            N = (x*x + y*y) % 9
            if N % 3 == 0:
                continue
            count += 1
            z = cut(L.add(pts[x], i*pts[y]))
            value = den * symbol(unit(z), h) % 3
            inv = pow(N, -1, 9)
            other = int(rows[x*inv % 9][-y*inv % 9])
            assert (value + N*other) % 3 == 0
            j = next(j for j in range(3) if pow(4, j, 9) in (N, 9 - N))
            blocks[j] = (blocks[j] - x*inv*value) % 3
    assert count == 72 and blocks == [0, 2, 1]
    print("Swapped cubic symbols", count, "signed blocks", blocks)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("usage: python3 -B swap.py /path/to/gp (assertions required)")
    audit(sys.argv[1])
