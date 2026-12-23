"""Transport the archived 27-trit signed inputs to the rational point tests."""
from fractions import Fraction
from math import comb
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from heights.bernardi import A, P_POINT, Q_POINT, add


def coordinate(point):
    # Use 2S directly, independently of the 54S shortcut.
    x, y = add(point, point)
    t = -x / y
    assert t.numerator % 3 == 0 and t.denominator % 3
    r = -sum(Fraction(comb(2*j, j) * A**j, 3*(4*j+1)) * t**(4*j+1)
             for j in range(9))
    return r.numerator * pow(r.denominator, -1, 3**27) % 3**27


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    m = 3**27
    a, b = (base / "independent/replay.txt").read_text().splitlines()[:2]
    h = -int(a.split()[1]) % m
    reg = int(b.split()[1])
    print("modulus", m, "h2", h)
    tests = [P_POINT, Q_POINT, add(P_POINT, Q_POINT)]
    coords = [coordinate(p) for p in tests]
    assert (coords[0]+coords[1]-coords[2]) % m == 0
    for name, r, residue in zip(("P", "Q", "P+Q"), coords, (2114, 281, 208)):
        value = r*h % m
        assert value % 2187 == residue and value == -2*r*reg % m
        print(name, "r", r, "C", value)
    assert coords[0] % 3 and reg % 3


if __name__ == "__main__":
    main()
