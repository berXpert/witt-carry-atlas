"""Cycle 18.1. Run with python3 check.py (standard library only)."""
from fractions import Fraction
from functools import lru_cache


def power(poly, exponent, modulus):
    """Nonnegative lift, truncated at len(poly) coefficients by byte slicing."""
    n = len(poly)
    # Each coefficient has at most n**(exponent-1) summands.
    bound = n**(exponent-1) * max(poly)**exponent
    size = max(1, (bound.bit_length()+7)//8)
    data = b"".join(x.to_bytes(size, "little") for x in poly)
    value = int.from_bytes(data, "little") ** exponent
    buf = (value & ((1 << (8*n*size))-1)).to_bytes(n*size, "little")
    return [int.from_bytes(buf[i:i+size], "little") % modulus
            for i in range(0, len(buf), size)]


def ghost_reader(cap):
    """Compute the two final coordinates using the defining ghost equations."""
    @lru_cache(None)
    def slot(prefix):
        if not prefix:
            return [1, 1] + [0]*(cap-1)
        k = len(prefix)
        scale = 3**k
        row = [0]*(cap+1)
        if scale <= cap:
            row[scale] = 1
        for i in range(k):
            p = raised(prefix[:i], k-i)
            weight = 3**i
            for j in range(1, cap+1):
                row[j] -= weight * p[j]
        assert all(x % scale == 0 for x in row)
        return [int(prefix[-1])] + [(x//scale) % 3 for x in row[1:]]

    @lru_cache(None)
    def raised(prefix, r):
        if r == 0:
            return slot(prefix)
        return power(raised(prefix, r-1), 3, 3**(r+1))

    def pair(word):
        a, next_a = slot(word+"0"), slot(word+"00")
        return a, [(y-x) % 3 for x, y in zip(a, next_a)]
    return pair


def quotient(num, den):
    """Solve den * q = num over F_3 by increasing degree."""
    assert den[0] and len(den) == len(num)
    q = []
    for i, c in enumerate(num):
        rest = sum(q[j]*den[i-j] for j in range(i))
        q.append(((c-rest)*den[0]) % 3)  # den[0] is its own inverse
    return q


def signed(x):
    return (0, 1, -1)[x % 3]


def first(poly):
    for j, c in enumerate(poly):
        if c % 3:
            return j, signed(c)
    raise ArithmeticError(f"unresolved through degree {len(poly)-1}")


def inspect(word, a, b, expected):
    d, alpha = first(a)
    e, beta = first(b)
    h = len(b)-1-e
    assert (d, e, h) == expected and 8*d == 7*e
    den = power(a[d:d+h+1], 8, 3)
    num = power(b[e:e+h+1], 7, 3)
    y = quotient(num, den)
    assert signed(y[0]) == beta**7 * alpha**8
    for lam in (-1, 1):
        j, c = first([y[0]-lam] + y[1:])
        assert j == (h if signed(y[0]) == lam else 0)
        order, leading = 8*d+j, signed(c*den[0])
        if word == SEED:
            # Direct residual in the original parameter, without division.
            n = 8*d+h+1
            left = power(b + [0]*(n-len(b)), 7, 3)
            right = power(a + [0]*(n-len(a)), 8, 3)
            assert first([l-lam*r for l, r in zip(left, right)]) == (order, leading)
        print(word, d, e, alpha, beta, lam, order, leading, j, Fraction(j, d),
              "quotient", d+h, e+h)


SEED = "10220011"


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("word d e alpha beta lambda I leading J J/d method A_end B_end")
    for gaps, expected in [
            (None, (63, 72, 1)),
            ([""], (1134, 1296, 9)),
            (["11", "12", "21", "22"], (3402, 3888, 27))]:
        words = [SEED] if gaps is None else [
            SEED+"011"+gap+"0"+c+c for gap in gaps for c in "12"]
        _, e, h = expected
        pair = ghost_reader(e+h)
        for word in words:
            inspect(word, *pair(word), expected)


if __name__ == "__main__":
    main()
