"""Split 2-descent on the six lower-rank controls. Exact arithmetic only."""
from fractions import Fraction
from itertools import product
from math import prod


def local(a, p):
    """Square class as sign, or parity of valuation and unit class."""
    if p == 0:
        return a < 0
    parity = 0
    while a % p == 0:
        parity ^= 1
        a //= p
    return parity, a % 8 if p == 2 else pow(a, (p-1)//2, p)


def span(rows):
    for mask in product((0, 1), repeat=len(rows)):
        yield tuple(prod(x**i for x, i in zip(col, mask)) for col in zip(*rows))


def classes(rows, primes):
    return {tuple(local(x, p) for x in row for p in primes) for row in rows}


def descent(n, P=None):
    q = n if n % 2 else n//2
    primes = [0, 2] + ([q] if q > 1 else [])
    torsion = [(-1, -n), (n, 2)]
    extra = (1, 1-4*n) if n % 2 else (5, 5-n)
    assert extra[0]*extra[1]*(2*n*(4 if n % 2 else 1)+extra[1]) % 8 == 1
    at_two = classes(span(torsion+[extra]), [2])
    assert len(at_two) == 8
    choices = [a for a, in span([(p or -1,) for p in primes])]
    good = [(a,b) for a,b in product(choices, repeat=2) if a*b > 0]
    good = [row for row in good if classes([row], [2]) <= at_two]
    if q > 1:
        at_q = classes(span(torsion), [q])
        assert len(at_q) == 4
        good = [row for row in good if classes([row], [q]) <= at_q]
    basis = torsion.copy()
    if n == 82:
        basis += [(41, 1), (1, 41)]
    if P:
        x, y = P
        assert y*y == x*(x*x-n*n)
        basis.append((x, x-n))
        twice = Fraction((x*x+n*n)**2, 4*y*y)
        assert twice > n and 4*twice.numerator**3 < n**27
        print(n, "x(2P)", twice, "index < 3")
    assert len(good) == 2**len(basis)
    assert classes(good, primes) == classes(span(basis), primes)
    p = 7 if n != 7 else 19
    orders = [1+sum((y*y-x*(x*x-n*n)) % l == 0 for x,y in product(range(l),repeat=2))
              for l in (3,p)]
    assert orders[0] == 4 and orders[1] % 3 != 0
    print(n, "good orders", orders, "Sel2 size", len(good))


def pairing():
    # A=(41,1,41). Rows are in cyclic order. Last two tangents matter.
    for coeff, pt, line in [((1,-41,164),(0,2,1),(0,-1,2)),
                            ((41,-41,-82),(3,1,2),(3,-1,-4)),
                            ((41,-1,-82),(7,41,2),(7,-1,-4))]:
        grad = [a*x for a,x in zip(coeff,pt)]
        assert sum(a*x for a,x in zip(grad,pt)) == 0
        assert all(a*line[-1] == b*grad[-1] for a,b in zip(grad,line))
    p, a, c = 41, 17, -2
    assert a*a % p == 2 and c*c == 4
    values = [(2-c) % p, (3*c-a-4) % p, (7*a-4) % p]
    unit = values[1]*values[2] % p
    assert all(values) and pow(unit,20,p) == p-1
    print("82 tangents mod 41", values, "product", unit, "symbol -1")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    for d in (1,10,58,82,5,7):
        descent(d, {5:(-4,6), 7:(25,120)}.get(d))
    pairing()
