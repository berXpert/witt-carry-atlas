"""Verify a nine-normal certificate using exact fractions."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache

# Per normal, corrections at primes 2,5,7,13 and allowed loss on the
# deficient side. Units of one millionth of a ternary digit.
rows = [
    (23214, 72685, -13329, 157856, 215427),
    (30929, -35029, -28759, -65286, 0),
    (11735, -35029, 9629, -46093, 0),
    (-111130, 207029, 29184, 334713, 0),
    (30929, 64970, -28759, 334713, 0),
    (-16678, 112576, 66455, 334713, 0),
    (30928, 64971, -28757, 134714, 199999),
    (-35739, -35029, 104575, 1381, 0),
    (30928, 64971, -28757, 134714, 199999),
]
primes = (2,5,7,13)

@lru_cache(None)
def log_lower(p):
    # 2^h <= p < 2^(h+1). Bound ln on [1,2] by the atanh series.
    def series(z):
        return 2*sum(z**k/k for k in range(1,31,2))
    def ln(v):
        h = v.bit_length()-1
        return h*series(F(1,3))+series(F(v-2**h,v+2**h))
    return ln(p)/(ln(3)+F(2,10**14))

def valuation(p, v):
    n = 0
    while v%p == 0:
        n += 1
        v //= p
    return n

def cuts():
    for i, row in enumerate(rows):
        for p, q in zip(primes, row):
            assert abs(F(q,10**6))*4 < log_lower(p)
        for v in range(1,125):
            surcharge = F(sum(q*valuation(p,v) for p,q in zip(primes,row)),10**6)
            for k in range(4):
                threshold = (25,27,24)[i//3] if k == 3 else 3**k
                if v < threshold or v == 3**k:
                    continue
                loss = F(row[4],10**6) if v<3**k else 0
                assert log_lower(v) >= k+surcharge-loss, (i,v,k)
    assert 125**3 > 27**4

def normals():
    # Store (x,y) for x + i sqrt(3) y, including quadrature weights.
    for x,y in [(1,0),(F(1,2),F(1,2)),(F(-1,2),F(1,2))]:
        for sign in (-1,0,1):
            t = F(sign*299,1000)
            r = F(3,40) if sign else F(17,20)
            yield r*(x-3*y*t), r*(y+x*t)

def geometry():
    ns = list(normals())
    for p in (3,)+primes:
        q = [F(row[primes.index(p)],10**6) if p!=3 else 0 for row in rows]
        for L in ([1] if p==3 else [log_lower(p),log_lower(p)+F(1,10**11)]):
            a = [(x*(L-c),y*(L-c)) for (x,y),c in zip(ns,q)]
            for s in product((-1,1),repeat=9):
                x,y = (sum(v*sign for v,sign in zip(coord,s)) for coord in zip(*a))
                assert x*x+3*y*y <= 4*L*L, (p,s)
    loss = sum(F(row[4],10**6)*min(abs(x),abs(x+3*y)/2,abs(x-3*y)/2)
               for row,(x,y) in zip(rows,ns))/2
    assert 6-loss > F(599881,100000)
    print("lower bound",6-loss)
    assert 3**19 > 2**30

def ranks():
    from pathlib import Path
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from research.chapter16.polygon26.check import rank, response
    data = {w:bytes(response(w)) for w in map("".join,product("012",repeat=6))}
    for k, expected in enumerate(([3]*6,[9]*6,[27]*4+[24,25]),1):
        got = [rank(data,2,17,j,k) for j in range(6)]
        assert got == expected
        print("cyclic",k,*got)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    ranks()
    cuts()
    geometry()
