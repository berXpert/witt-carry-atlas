"""Finite consistency checks for the two model identifications in specialization.md."""
from fractions import Fraction
from pathlib import Path

SIGNED = Path(__file__).resolve().parents[1] / "signed"


def examples(folder, label, count):
    rows = []
    for line in (SIGNED / folder / "replay.txt").read_text().splitlines():
        if line.startswith(label):
            rows.append(tuple(map(int, line.split("[")[1].rstrip("]").split(","))))
    assert len(rows) == count
    return rows


def check_kim(a, b):
    t = Fraction(a, b)
    A = b**4 * (27*t**4 - 18*t**2 - 1)
    B = b**6 * 4*t*(27*t**4 + 1)
    assert A == -(b**4 + 18*a*a*b*b - 27*a**4)
    assert B == 4*a*b*(b**4 + 27*a**4)
    assert -16*(4*A**3 + 27*B**2) == 64*(b**4 - 18*a*a*b*b - 27*a**4)**3 != 0


def zywina(t, scale):
    A = -20*(t + 16)
    B = 64*(t + 16)*(t + 25)
    disc = 16*B**2*(A**2 - 4*B)
    assert disc == 2**20 * 9*t*(t + 16)**3*(t + 25)**2 != 0
    return A/scale**2, B/scale**4, disc/scale**12


def check_triple(m, n, q, r):
    assert m + 16*n*n == 729*q and m + 25*n*n == 72*r
    assert zywina(Fraction(m, n*n), Fraction(18, n)) == (
        -45*q, 32*q*r, 2**14*q**3*r**2*m
    )


def check_local():
    for c in (1, 2):
        a, b, disc = zywina(729*c - 16, Fraction(18))
        assert (a, b) == (-45*c, 4*c*(81*c+1))
        assert disc.denominator == 1 and disc.numerator % 3
        assert 1 + sum((y*y - x**3 - c*x) % 3 == 0
                       for x in range(3) for y in range(3)) == 4
    for prime, exponent in ((7, 1), (13, 3), (37, 6)):
        a, b, disc = zywina(prime**exponent, Fraction(1))
        assert (a % prime, b % prime) == (-320 % prime, 160**2 % prime)
        assert 16*(a*a - 3*b) % prime
        assert disc % prime**exponent == 0 and disc % prime**(exponent+1)
        if exponent > 1:
            assert pow(160, (prime-1)//2, prime) == 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for _, _, s, *_ in examples("hessepair", "k, j, s, A, B, signed degree", 7):
        check_kim(4*s*s, (1-3*s*s)**2)
    for ell, p, q, r, *_ in examples("fixedrank", "l p q r, shift, layer, lower bound", 11):
        check_triple(ell**3*p, 1, q, r)
    check_triple(7, 5, Fraction(407, 729), Fraction(632, 72))
    check_local()
    print("Models verified on 7 Hesse and 11 prime-triple rows, n=5 and local samples.")
