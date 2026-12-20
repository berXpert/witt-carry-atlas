"""Small, full-degree integral ghost checks for the 05.1 handover. Requires SymPy."""
from itertools import product

from sympy.polys.rings import ring
from sympy.polys.domains import ZZ

R, X = ring("X", ZZ)


def ghost(p, row, k):
    return sum(p**i * row[i]**(p**(k-i)) for i in range(k+1))


def recover(p, ghosts):
    """Triangular recovery, checking every integral division."""
    row = []
    for k, g in enumerate(ghosts):
        rem = g - ghost(p, row+[R.zero], k)
        y = rem.quo_ground(p**k)
        assert y * p**k == rem
        row.append(y)
    return row


def difference(p, y):
    g = [ghost(p, y, i) for i in range(len(y))]
    return recover(p, [g[0]] + [g[i] - p*g[i-1] for i in range(1, len(g))])


def check_top(f, degree):
    assert f.degree() == degree and f.LC == -1 and f.get((0,), 0) == 0


def check(p, last):
    coords = gaps = transitions = 0
    # A prefix of length s has its terminal coordinate at n=s+1.
    for s in range(last):
        for w in product(range(p), repeat=s):
            n = s+1
            digits = [R.one] + [R(b) for b in w] + [R.zero]*(last-s)
            y = recover(p, [ghost(p, digits, k)+X**(p**k) for k in range(last+1)])[n:]
            r = difference(p, y)
            for j, f in enumerate(r):
                degree = p**(n+j)-1
                check_top(f, degree)
                assert (f-y[j]).degree() <= p**(n+j)-p
                coords += 1
                if j >= 2:
                    check_top(f-r[j-2]**p, degree)
                    gaps += 1
            if len(y) < 2:
                continue
            for b in range(p):
                def delta(k):
                    return (y[0]+b)**(p**k)-R(b)**(p**k)
                shifted = recover(p, [ghost(p, y, k)+R(b)**(p**k)
                                     for k in range(len(y))])[1:]
                child = difference(p, shifted)
                for j in range(len(child)):
                    assert p*ghost(p, child, j) == (ghost(p, r, j+1)
                                                    - delta(j+1) + p*delta(j))
                    transitions += 1
    print(f"p={p}: {coords} coordinates, {gaps} discrepancies, {transitions} append identities")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    for prime, last in [(2, 6), (3, 4), (5, 3)]:
        check(prime, last)
