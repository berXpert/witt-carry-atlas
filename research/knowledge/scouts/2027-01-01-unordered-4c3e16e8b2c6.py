"""Cycle 6 head certificate + bounded scout: unordered model pair.
Run from Atlas root with the pinned existing direct C++ driver. No external calls.
The all-width transfer is in the accompanying note, conditional on earlier
research lemmas; this program tests actual integer ghost rows through level 8.
"""
import argparse
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from subprocess import check_output
import sys

CHAPTER = Path(__file__).resolve().parents[2] / 'chapter15'
sys.path.insert(0, str(CHAPTER))
from derivative.check import ghost, predict
from recheck.branches import displacement
from ratio3.check import divide

N = 3329


def read(driver, h, v, b, n, independent=False):
    word = '1' * (2*h) + '2' + '1' * (2*v) + str(b)
    expected_p = predict(h+v, h) + (displacement(h, v) if b == 1 else 0)
    cap = expected_p + 6*n - 2
    data = check_output([str(driver), word, '1', str(cap)])
    assert data.endswith(b'\n') and len(data) == cap+2
    row = data[:-1]
    assert not row.strip(b'012') and not row[1::2].strip(b'0')
    p = next(i for i, c in enumerate(row) if i % 3 and c != 48)
    assert p == expected_p and p % 6 == 4
    L, R = row[p-2:cap+1:3], row[p:cap+1:3]
    assert len(L) == 2*n+1 and len(R) == 2*n
    assert not L[1::2].strip(b'0') and not R[1::2].strip(b'0')
    H = divide(L[::2], R[::2])
    assert len(H) == n+1 and H[0] == 0
    # Independently check the quotient by multiplying with packed integer
    # convolution. Each coefficient is <= 4(n+1) < 2^16 before reduction.
    assert 4*(n+1) < 65536
    def pack(s):
        return int.from_bytes(b''.join(int(x).to_bytes(2, 'little') for x in s), 'little')
    raw = pack(H) * pack(x-48 for x in R[::2])
    assert all(((raw >> (16*i)) & 65535) % 3 == L[2*i]-48 for i in range(n+1))
    if independent:
        a = ghost(word, cap)
        assert row == bytes(48+x for x in a)
        P, Q = a[p:p+6*n:6], a[p+4:p+6*n:6]
        f = []
        for j, u in enumerate(Q):
            f.append((u - sum(t*P[j-i] for i,t in enumerate(f))) * P[0] % 3)
        assert H == bytes([0, *f])
    return H


def expected_head(w, H):
    h, v, b = w
    if h == 1:
        if v < 3 or (v, b) == (3, 2):
            assert tuple(H[1:3]) == (1, 2)
        else:
            assert tuple(H[:5]) == (0, 0, 0, 2, 2)
    elif h == 2:
        assert tuple(H[:3]) == (0, 0, 1)
    elif h == 3:
        assert tuple(H[1:3]) == (2, 2)
    else:
        assert tuple(H[:5]) == (0, 0, 0, 1, 0)


def orientation(H):
    """Given >=5 coefficients in z of a signed on-family quotient."""
    i = next(j for j in range(1, 5) if H[j])
    if i == 1:
        assert H[2] in (1, 2)
        return 1 if H[2] == 2 else 2
    if i == 2:
        return 1 if H[2] == 1 else 2
    assert i == 3
    assert (H[3], H[4]) in ((2,2), (1,0), (1,1), (2,0))
    return 1 if (H[3], H[4]) in ((2,2), (1,0)) else 2


def observe(H, sgn, shift, unit):
    # Equivalent normalized pair (H-1,H+1) in s, then both receive the
    # same arbitrary unit and shift. Intentionally swap the model labels.
    hz = [0] * (2*len(H)-1)
    hz[::2] = H
    def model(a):
        q = hz[:]
        q[0] = a
        return bytes(48 + sum(q[i-j]*x for j,x in enumerate(unit) if j <= i) % 3
                     for i in range(len(q)))
    m, p = model(2), model(1)
    if sgn == 2:
        m,p = p,m
    m,p = b'0'*shift+m, b'0'*shift+p
    s = len(m)-len(m.lstrip(b'0'))
    assert s == len(p)-len(p.lstrip(b'0')) == shift
    l = bytes(48+(-x-y)%3 for x,y in zip(m[s:],p[s:]))
    r = bytes(48+(x-y)%3 for x,y in zip(m[s:],p[s:]))
    v = divide(l, r[:-1])
    assert not any(v[1::2])
    q = v[::2]
    assert q == bytes(x*sgn%3 for x in H)
    assert orientation(q) == sgn
    return bytes(x*sgn%3 for x in q)


def contact(A, B, opposite=False):
    if opposite:
        return next((n for n,(a,b) in enumerate(zip(A,B)) if (a+b)%3), None)
    return next((n for n,(a,b) in enumerate(zip(A,B)) if a != b), None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('driver', type=Path)
    args = parser.parse_args()
    driver = args.driver.resolve()
    # Independent packed modular ghost and schoolbook quotient control:
    # all 24 short seeds, including the new fourth coefficient at 1,3,+.
    print('short seeds: h v b H[0..12]')
    for w in product(range(1,5), range(1,4), (1,2)):
        H = read(driver, *w, 12, independent=True)
        expected_head(w, H)
        print(*w, ''.join(map(str,H)), flush=True)
    print('24 independent full-row and quotient controls passed')

    W = [(h,k-h,b) for k in range(2,9) for h in range(1,k) for b in (1,2)]
    H = {}
    heads = Counter()
    for h,v,b in W:
        w = h,v,b
        q = H[w] = read(driver, *w, N)
        expected_head(w, q)
        assert orientation(q) == 1
        heads[tuple(q[:5])] += 1
        for sg in (1,2):
            assert observe(q, sg, (h+v+b)%7, (1+b%2,h%3,v%3,2)) == q
    P = {}
    for a,b in combinations(W,2):
        m,p = contact(H[a],H[b]), contact(H[a],H[b],True)
        assert m is not None and p is not None and p <= 4
        P[a,b] = (m,p)
    # Global opposite-contact classifications and sharp necessity.
    a,b = (1,3,1),(4,1,1)
    assert contact(H[a],H[b],True) == 4
    assert H[a][:4] == bytes(-x%3 for x in H[b][:4])
    assert H[a][4] != -H[b][4]%3
    assert contact(H[1,1,1], H[3,1,1], True) == 2
    print('heads', sorted(heads.items()))
    print('K words pairs max_labeled max_opposite max_unordered per_word_changes')
    labeled = [6,17,36,125,407,1046,3329]
    opposite = [1,2,2,4,4,4,4]
    for k in range(2,9):
        S = {w for w in W if sum(w[:2]) <= k}
        rows = [(a,b,m,p) for (a,b),(m,p) in P.items() if a in S and b in S]
        n = max(m for _,_,m,_ in rows)
        s = max(p for _,_,_,p in rows)
        u = max(max(m,p) for _,_,m,p in rows)
        changes = 0
        for w in S:
            pairs = [(m,p) for a,b,m,p in rows if w in (a,b)]
            changes += max(m for m,p in pairs) != max(max(m,p) for m,p in pairs)
        assert (n,s,u,changes) == (labeled[k-2],opposite[k-2],labeled[k-2],0)
        assert [(a,b) for a,b,m,p in rows if m==n] == [((k-1,1,1),(k-1,1,2))]
        print(k,len(S),len(rows),n,s,u,changes,flush=True)

    # Counter-control: sign normalization alone is not a universal decoder.
    # A distinct synthetic opposite pair must remain indistinguishable.
    a = bytes([0,0,0,1,2]); b = bytes(-x%3 for x in a)
    assert a != b and contact(a,b,True) is None
    print('synthetic opposite pair: correctly unresolved; 112 shifted/unit/orientation checks passed')

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    main()
