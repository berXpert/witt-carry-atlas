"""Independent ternary elimination for RR30 at actual 45."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')


def load(c,n):
    pts = sorted(tuple(map(int,row)) for row in
                 (Path(sys.argv[1])/f'{c}.txt').read_text().splitlines())
    assert len(pts)==len(set(pts))==n
    assert all(len(p)==2*(6+c//3) and max(p)<3 for p in pts)
    return pts


R = load(42,276)
index = {p:i for i,p in enumerate(R)}
# Three bits per trit. The third bit detects sums of at least three.
one = sum(1<<(3*i) for i in range(len(R)))


def pack(values):
    return sum((v%3)<<(3*i) for i,v in enumerate(values))


def unpack(v):
    return [(v>>(3*i))&3 for i in range(len(R))]


def add(a,b):
    s = a+b
    return s-3*(((s+one)>>2)&one)


def insert(B,v):
    while v:
        k = (v.bit_length()-1)//3*3
        if v>>k==2:
            v = add(v,v)
        if k not in B:
            B[k] = v
            return True
        v = add(v,add(B[k],B[k]))
    return False


def basis(rows):
    B = {}
    for row in rows:
        insert(B,row)
    return B


def grid(p):
    u,v = p[:20],p[20:]
    x = u[0]
    assert x and not v[7]
    s = [x,-x,x,0,0,u[5],x]+[-t for t in v[7:]]
    s[8] += x
    s[11] -= v[7]
    s[14] -= v[8]+x
    s[17] -= v[9]
    s += [x,0,x,0,0,0,-x,*v[7:]]
    return [a-b for a,b in zip(p,s)]+[(u[5]-v[7])**2-1]


# Use the RR24 linear and quadratic grid equations. Grow the entire
# preceding layer each time, including multiplication by Z.
*linear,quad = map(pack,zip(*map(grid,R)))
coords = [one,*map(pack,zip(*R))]
step = [unpack(v) for v in basis(coords).values()]


def grow(B):
    out = {}
    for row in B.values():
        r = unpack(row)
        for f in step:
            insert(out,pack(a*b for a,b in zip(r,f)))
    return out


K = [{},basis(linear)]
C = basis(coords)
symbols = dict(zip('XYUVWZ',[coords[i] for i in (6,9,15,12,18,0)]))
assert len(C)==len(K[1])+6==len(basis([*K[1].values(),*symbols.values()]))
for d in range(2,5):
    k = grow(K[-1])
    if d==2:
        insert(k,quad)
    K.append(k)


@lru_cache(None)
def term(t):
    if not t:
        return one
    return pack(a*b for a,b in zip(unpack(term(t[:-1])),unpack(symbols[t[-1]])))


H = [(),('X','Y'),('XU','XZ','YU','YZ'),('XUZ','YUU','YUZ'),('YUUZ',)]
for d in range(1,5):
    assert len(basis([*K[d].values(),*map(term,H[d])]))==len(K[d])+len(H[d])
for t in ['XX','XY','YY','XV','XW','YV','YW','XZZ','YZZ','XUU','YUUU']:
    assert not insert(K[len(t)].copy(),term(t))


def where(S):
    return sum(3<<(3*index[p]) for p in S)


def restrict(B,mask):
    return basis(v&mask for v in B.values())


O = where(p for p in R if p[25] and p[0]!=p[20])
assert all(not insert(restrict(K[1],O),term(t)&O) for t in 'XY')
print('independent parent-to-O monomials',H[1:])
print('annihilation and truncation relations verified')


def generators(key):
    return {1:['Y','XU','XZ'],70:['XU'],66:['XU','YU'],
            64:['L','XU'],-64:['R','XU']}[key]


symbols['L'] = add(symbols['X'],add(symbols['Y'],symbols['Y']))
symbols['R'] = add(symbols['X'],symbols['Y'])


def ideal(key):
    rows = []
    gains = []
    dims = []
    for d in range(1,5):
        Q = K[d].copy()
        rows = [w+b for w in rows for b in 'UZ']
        for t in rows:
            insert(Q,term(t))
        old = len(Q)
        for t in generators(key):
            if len(t)==d:
                assert insert(Q,term(t))
                rows.append(t)
        gains.append(len(Q)-old)
        dims.append(len(Q)-len(K[d]))
    print('kernel',key,'generators',generators(key),'dimensions',dims,'new',gains)
    return dims


dimensions = {k:ideal(k) for k in (1,70,66,64,-64)}


@lru_cache(None)
def verify(key,mask):
    for d in range(1,5):
        B = restrict(K[d],mask)
        for t in generators(key):
            if len(t)==d:
                assert not insert(B,term(t)&mask)
        old = len(B)
        for t in H[d]:
            insert(B,term(t)&mask)
        assert len(H[d])-(len(B)-old)==dimensions[key][d-1]


# Reconstruct every minimum at actual 45 using the RR29 classification.
P = load(45,708)
O = [p for p in P if p[26] and p[0]!=p[21]]
E = [p for p in P if p[26] and p[0]==p[21]]
M = [p for p in P if not p[26] and p[2]]
assert (len(O),len(E),len(M))==(324,24,36)
shifts = Path(__file__).resolve().parents[2]/'rr29/review/shifted.txt'
small = [[(E+M)[int(i)] for i in row.split()] for row in shifts.read_text().splitlines()]
count,seen = Counter(),set()
for sign in (1,-1):
    for j,k,A,B,C in product(range(3),repeat=5):
        if A==C:
            continue
        selected = [p for p in O if p[0]*p[26]%3==sign%3 or (
            p[11]==j*p[0]%3 and p[17]==k*p[0]%3 and
            (p[20]==A*p[0]%3 or (p[20]==C*p[0]%3 and p[14]==B*p[0]%3)))]
        for em in small:
            W = frozenset(selected+em)
            assert len(W)==184 and W not in seen
            seen.add(W)
            for a in range(3):
                S = {p[:20]+p[21:-1] for p in W if -p[20]%3==a}
                key = 1 if a else (64*sign if len(S)==64 else len(S))
                verify(key,where(S))
                count[key] += 1
assert len(seen)==972 and count=={1:1944,70:324,66:324,64:162,-64:162}
print('actual 45 minima',len(seen),'slice counts',sorted(count.items()))
