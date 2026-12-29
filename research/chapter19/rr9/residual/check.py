"""RR9: all-degree image ranks by flat restrictions and residual products."""
from itertools import accumulate, product
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')

CHAPTER = Path(__file__).resolve().parents[2]
rows = {}
for line in (CHAPTER/'rr8/image/rows.txt').read_text().splitlines():
    jet,h,trit,mult = line.split()
    p = tuple(map(int,jet))
    assert len(p)==30 and p not in rows and p[0] and p[15]
    rows[p] = int(h)
assert len(rows)==26376


def defects(p,sign=None):
    """Linear equations cutting out the affine span of the 32808 flats."""
    x = p[0] if sign is None else sign
    # Retain U0 and V6 through V27 as free coordinates, and x if pooled.
    q = [x,-x,x,0,0,p[5]] + [x]+[-v for v in p[22:]] + [x,0,x,0,0,0,-x,*p[22:]]
    q[8] += x
    q[11] -= p[22]
    q[14] -= p[23]+x
    assert len(q)==30
    return tuple((u-v)%3 for u,v in zip(p,q))


def geometry():
    tuples = set()
    for p,h in rows.items():
        x,delta = p[0],(p[5]-p[22])%3
        q = (p[21]+x)*(p[8]-p[4])-(p[11]+p[26]+p[22])*(p[5]+p[26])-p[20]*p[5]
        assert (delta**2-1-q)%3==0
        assert (not any(defects(p))) == (h==32808)
        if h==32808:
            assert delta and x==p[15]
            tuples.add((x,delta,*p[22:]))
    assert len(tuples)==4*3**8
    print('flat product',len(tuples),'residual',len(rows)-len(tuples),'quadratic identities',len(rows))


def times(v,w):
    return tuple(a*b%3 for a,b in zip(v,w))


def span(vectors):
    """Column elimination over F3. No more than 132 pivots in memory."""
    basis = {}
    for v in vectors:
        while any(v):
            j = next(j for j,e in enumerate(v) if e)
            if j not in basis:
                basis[j] = tuple(e*v[j]%3 for e in v)
                break
            v = tuple((a-v[j]*b)%3 for a,b in zip(v,basis[j]))
    return list(basis.values())


def ranks(points,start,degree):
    # Multiply by affine coordinates to raise the allowed degree by one.
    affine = span([(1,)*len(points),*zip(*points)])
    space = span(start)
    result = [0]*degree+[len(space)]
    while len(space)<len(points):
        previous = len(space)
        space = span(times(u,v) for u in affine for v in space)
        assert len(space)>previous
        result.append(len(space))
    return result


def flat(factors):
    # Cumulative product-box ranks for 'factors' two-point coordinates.
    coeff = [1]
    for n in [2]*factors+[3]*8:
        out = [0]*(len(coeff)+n-1)
        for i,a in enumerate(coeff):
            for k in range(n):
                out[i+k] += a
        coeff = out
    assert coeff==coeff[::-1]
    return list(accumulate(coeff))


def at(seq,d):
    return seq[min(d,len(seq)-1)] if d>=0 else 0


def profile(label,subset,factors,sign=None):
    rem = [p for p in subset if rows[p]!=32808]
    direct = ranks(rem,[(1,)*len(rem)],0)
    base = flat(factors) if factors else [0]
    extra = ranks(rem,zip(*(defects(p,sign) for p in rem)),1) if factors else direct
    D = max(len(base),len(extra))-1
    total = [at(base,d)+at(extra,d) for d in range(D+1)]
    assert total[-1]==len(subset)
    print(label,'points',len(subset),'saturation',D)
    print('  residual alone',direct)
    print('  residual after flat restriction',extra)
    print('  flat',base)
    print('  total',total)
    if factors:
        correction = []
        for d in range(-1,D+1):
            gap = at(total,d)+at(total,D-1-d)-len(subset)
            assert gap==at(extra,d)+at(extra,D-1-d)-len(rem)
            correction.append(gap)
        print('  complementary correction d=0..D-1',correction[1:-1])
    return total


geometry()
by_sign = {}
for x,s in product((1,2),repeat=2):
    sub = [p for p in rows if (p[0],p[15])==(x,s)]
    by_sign[x,s] = profile((x,s),sub,int(x==s),x)
assert by_sign[1,1]==by_sign[2,2] and by_sign[1,2]==by_sign[2,1]
pooled = profile('pooled',list(rows),2)
cost = [sum(at(seq,d) for seq in by_sign.values())-n for d,n in enumerate(pooled)]
print('dimension lost by pooling',cost)

direct = [int(line.split()[2]) for line in
          (CHAPTER/'rr8/filtration.txt').read_text().splitlines() if ' evaluation ' in line]
assert direct==[v for seq in [*by_sign.values(),pooled] for v in seq[:5]]
print('RR8 direct checks',len(direct))

# Independent comparison suggested by the RR9 reviewer. Pair observations
# under negation, then interpolate on one choice of sign in each pair.
assert all(rows[tuple(-z%3 for z in p)]==h for p,h in rows.items())
for j,name in ((0,'x=1'),(15,'s=1')):
    half = profile(name,[p for p in rows if p[j]==1],1,1)
    assert pooled==[at(half,d)+at(half,d-1) for d in range(len(pooled))]
print('both parity splits agree')
