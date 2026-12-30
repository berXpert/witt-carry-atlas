"""Check ternary polygon witnesses and all short integer cut inequalities."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chapter15" / "review"))
from check import response


def rank(rows, start, end, j, k):
    blocks = {}
    for word, row in rows.items():
        w = word[j:] + word[:j]
        blocks.setdefault(w[:k], {})[w[k:]] = row[start:end+1]
    basis = {}
    for block in blocks.values():
        vector = list(b"".join(block[t] for t in sorted(block)))
        for i, x in enumerate(vector):
            if not x:
                continue
            if i not in basis:
                basis[i] = [x*y % 3 for y in vector]
                break
            vector[:] = [(a-x*b) % 3 for a, b in zip(vector, basis[i])]
    return len(basis)


def polygon(n, windows):
    rows = {w: bytes(response(w)) for w in map("".join, product("012", repeat=n))}
    size = 3**(n+1)
    assert all(len(row) == size for row in rows.values())
    width = 2*n-3
    for a in range(size-width+1):
        assert len({row[a:a+width] for row in rows.values()}) < 3**n
    print(n, "excluded width", width, "starts", size-width+1)
    for a, b, expected in windows:
        count = len({row[a:b+1] for row in rows.values()})
        if b-a+1 == width+1:
            assert count == 3**n
        ranks = [rank(rows, a, b, j, (n+1)//2) for j in range(n)]
        assert ranks == expected
        print(a, b, count, ranks)


def valuation(p, v):
    h = 0
    while v % p == 0:
        h += 1
        v //= p
    return h


def bounds():
    for P in range(1, 125):
        x, y, z = (valuation(p, P) for p in (2, 5, 13))
        for k in (0, 2):
            if P >= (8 if k == 2 else 1):
                assert P**25 * 3**x >= 3**(25*k)
            if P >= 3**k:
                assert P**25 >= 3**(25*k+2*x)
        for k in range(4):
            if P >= (25 if k == 3 else 3**k):
                assert P**25 * 3**(y+z) >= 3**(25*k)
            if P >= (26 if k == 3 else 3**k):
                assert P**25 * 3**z >= 3**(25*k+y)
            if P >= 3**k:
                assert P**25 >= 3**(25*k+max(2*(y+z), y+4*z))
    # Beyond 124 every positive surcharge is at most a quarter of the log.
    assert 2**25 >= 3**8 and 5**25 >= 3**16 and 125**3 >= 27**4
    print("cut inequalities passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    bounds()
    polygon(4, [(2, 9, [9, 9, 9, 8]), (33, 38, [9, 9, 8, 9])])
    polygon(5, [(2, 19, [27]*4+[26]), (63, 70, [27, 27, 25, 27, 27])])
    polygon(6, [(2, 17, [27]*4+[24, 25]), (2, 18, [27]*4+[26, 25]),
                (2, 19, [27]*5+[25]), (2, 20, [27]*5+[26]),
                (172, 181, [27, 27, 27, 25, 27, 27])])
