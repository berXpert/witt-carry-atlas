"""Independent finite polynomial tests for carry.py, Python 3.9+."""
from fractions import Fraction
from math import comb
from random import Random

from carry import extend, product, quadratic, recover, residue


def add(f, g, sign=1):
    y = [0]*max(len(f), len(g))
    for i, a in enumerate(f):
        y[i] += a
    for i, a in enumerate(g):
        y[i] += sign*a
    return y


def multiply(f, g):
    y = [0]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            y[i+j] += a*b
    return y


def divide(f, d):
    assert d[-1] == 1
    y = f.copy()
    q = [0]*max(0, len(f)-len(d)+1)
    for j in reversed(range(len(q))):
        a = q[j] = y.pop()
        for i, b in enumerate(d[:-1]):
            y[j+i] -= a*b
    return q, y


def modulus(levels):
    # Build Phi from (X^(3q)-1)/(X^q-1) and translate only after multiplication.
    d = [1]
    for n in levels:
        q = 3**(n-1)
        u = [-1] + [0]*(q-1) + [1]
        v = [-1] + [0]*(3*q-1) + [1]
        a, b = divide(v, u)
        assert not any(b)
        d = multiply(d, a)
    return [sum(a*comb(j, i) for j, a in enumerate(d)) for i in range(len(d))]


def check():
    assert __debug__, "enable assertions"
    d = modulus([1, 3])
    assert d[:3] == [9, 90, 651]
    f = add([9], multiply(d, [-1, 10]))
    assert f[:3] == [0, 0, 249]
    assert quadratic([1, 3], [9]) == recover([1, 3], 2, [9]) == 6
    print("Phi3 Phi27: D[:3] =", d[:3], "R=9 gives", f[:3], "and 249 mod 9 = 6")
    # At r=e, dropping the correction would emit trit 1 for the zero input.
    c = modulus([3])
    assert c[18] == 1 and extend([1], 3, 18, [], c) == (0, 0)
    print("boundary: r=18, delta=Phi27, trit corrected from 1 to 0")
    for levels, r, rep in [([1, 3], 2, [3]), ([1, 3], 2, [9, 3]),
                           ([1], 3, [3]), ([2], 1, [Fraction(1, 3)])]:
        try:
            recover(levels, r, rep)
        except ValueError:
            continue
        raise AssertionError("expected incompatible data")
    print("rejected 4 incompatible or nonintegral inputs")
    rng = Random(1303)
    count = sharpened = extensions = 0
    for levels in [[1], [2], [1, 3], [2, 4], [1, 3, 5], [1, 2, 3]]:
        d = modulus(levels)
        assert product(levels, len(d)-1) == d
        m, e = len(levels), 2 * 3**(min(levels)-1)
        if len(levels) > 1:
            prev = modulus(levels[:-1])
        for r in range(25):
            h, j = divmod(r, e)
            precision = m+h
            lossy = [0]*j + [3**(precision-1)]
            assert recover(levels, r, lossy) in (3**(m-1), 2*3**(m-1))
            sharpened += 1
            for _ in range(4):
                tail = [rng.randint(-1000, 1000) for _ in range(len(d)+4)]
                f = [0]*r + tail
                _, rep = divide(f, d)
                ans = tail[0] % 3**m
                assert recover(levels, r, rep) == ans
                truncated = [x % 3**precision for x in rep[:r+1]]
                assert recover(levels, r, truncated) == ans
                if r == 2:
                    assert quadratic(levels, rep) == ans
                twist = [Fraction(i, 2) for i in tail[:r+1]]
                rep2 = add(rep, multiply(twist, d))
                assert recover(levels, r, rep2) == ans
                if m > 1:
                    _, old = divide(f, prev)
                    delta, rem = divide(add(rep, old, -1), prev)
                    assert not any(rem)
                    assert extend(levels[:-1], levels[-1], r, old, delta) == (
                        ans // 3**(m-1), ans)
                    extensions += 1
                count += 1
    print(count, "monic remainder, precision and representative checks")
    print(sharpened, "sharp uniform precision witnesses")
    print(extensions, "nested extensions")
    assert residue(Fraction(-1, 2), 9) == 4


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    check()
