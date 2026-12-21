"""Series arithmetic for limiting 121 profiles over F_3. Python 3.10+.

Work with H and Y in u=t^27 and normalized series in the independent variable X.
Only the reference tests use integer labels, modular inverses or the old encoder.
"""
import argparse
from functools import lru_cache
from itertools import product

import adic
import check as ghost
from check import mul, pw, minus, lead

# A normalized series stores the constant term 1. Its argument is based at zero.
N = 28  # coefficients through X^27
J = 12*N  # common output cutoff in u
PARAMS = {'E': (18, 1), 'F': (16, 4)}
ONE_X = [1, 1] + [0]*(N-2)


def tail(y):
    assert y[0] == 1
    return [0, *y[1:]]


def substitute(f, g):
    """f(g-1). Use Horner's rule, independently of the profile formulas."""
    z = tail(g)
    y = [0] * len(g)
    for a in reversed(f):
        y = mul(y, z)
        y[0] = a
    return y


def expand(y, target):
    """Solve P(y-1) = target for P through degree N-1."""
    v = tail(y)
    d, _ = lead(v)
    assert (N-1)*d < len(y)
    x = [1] + [0]*(len(y)-1)
    residual = target[:]
    p = []
    for i in range(N):
        # Both nonzero scalars in F_3 are self-inverse.
        c = residual[i*d] * x[i*d] % 3
        p.append(c)
        if c:
            residual = [(a-c*b) % 3 for a,b in zip(residual,x)]
        x = mul(x,v)
    if any(residual[:N*d]):
        raise ValueError("failed series comparison")
    return p


def tag(p):
    """f(mu) from a unit power (1+X)^mu using only two coefficients."""
    h, j = p[1], p[3]
    assert p[0] == 1 and h
    return ((h*h-1)//3 + 2*h*j) % 3


def normalize(hs, y):
    """Send a promised profile to a common unit in F_3[[X]]."""
    a, b = y[12], y[14]
    if (a+b)%3 == 0:
        raise ValueError("invalid first coefficients")
    r = -b*(a+b) % 3
    p = expand(y, hs[r])
    route = {2:'E', 0:'F'}[(r+tag(p)) % 3]
    A, B = PARAMS[route]
    c = mul(pw(ONE_X,A), adic.inv(pw(p,B)))
    assert substitute(c,y)[:J] == mul(pw(y,A),adic.inv(pw(hs[r],B)))[:J]
    return route, tuple(c)


def add(c,d):
    return tuple(mul(c,d))


def multiply(c,d):
    return tuple(substitute(c,d))


def revert(w):
    """Solve w(z-1) = 1+X. Each correction fixes one higher coefficient."""
    z = [1]+[0]*(len(w)-1)
    assert w[0] == 1 and w[1]
    for i in range(1,len(w)):
        z[i] = ((i==1)-substitute(w[:i+1],z[:i+1])[i])*w[1] % 3
    return z


def renderer(hs):
    @lru_cache(None)
    def render(c, route=None):
        if route is None:
            route = 'F' if c[1] == 0 else 'E'  # choose E in the overlap
        A,B = PARAMS[route]
        w = mul(pw(ONE_X,A),adic.inv(c))
        if not w[1]:
            raise ValueError("unavailable route")
        # P^B=w, so f(mu)=f(A-q)-f(B).
        r = ((2 if route=='E' else 0) - tag(w) + tag(pw(ONE_X,B))) % 3
        h = pw(hs[r][:J],B)
        y = substitute(revert(w),h)
        assert substitute(w,y) == h
        return tuple(y)
    return render


def check_all(hs):
    render = renderer(hs)
    profiles = {}
    for v,(A,B) in PARAMS.items():
        for lam in range(1,81):
            if lam % 3 == 0:
                continue
            q = (A-B*pow(lam,-1,81)) % 81
            y = adic.encode(hs,lam,v)
            route,c = normalize(hs,y)
            assert route==v and list(c)==pw(ONE_X,q)
            assert render(c,v) == tuple(y[:J])
            profiles[v,q] = y,c
    assert len(profiles)==108
    assert len({tuple(y) for y,c in profiles.values()})==108
    assert len({c for y,c in profiles.values()})==81
    print('108 round trips, 81 common series, 27 double representations.')
    for q in range(2,81,3):
        assert profiles['E',q][1]==profiles['F',q][1]
    count = 0
    for ((_,q),(_,c)),((_,p),(_,d)) in product(profiles.items(),repeat=2):
        for z,k in ((add(c,d),(q+p)%81),(multiply(c,d),q*p%81)):
            v = 'E' if k%3 else 'F'
            expected, ref = profiles[v,k]
            assert z==ref and render(z)==tuple(expected[:J])
            count += 1
    print(count//2,'ordered sums and',count//2,'ordered products passed.')
    for y,c in profiles.values():
        assert add(add(c,c),c)==multiply(c,tuple(pw(ONE_X,3)))
        assert list(add(add(c,c),c))==[c[i//3] if i%3==0 else 0 for i in range(N)]
    print('108 Frobenius checks.')
    def distance(i,j):
        return lead(minus(profiles[i][0],profiles[j][0]))[0]*27
    assert distance(('E',1),('F',8))==1134
    assert distance(('F',3),('E',1))==324
    assert distance(('F',3),('F',24))==324
    assert distance(('E',1),('E',10))==3402
    assert distance(('F',3),('F',12))==2916
    print('Sharp drops 1134 -> 324 and 3402 -> 2916 reproduced.')
    for v,w in product('EF',repeat=2):
        c,d = profiles[v,17][1],profiles[w,17][1]
        # 34 is represented by H_1^(-1/16), 289 by H_2^(-1/271).
        for z,r,b in [(add(c,d),1,16),(multiply(c,d),2,271)]:
            assert mul(pw(render(z),b),hs[r][:J])==[1]+[0]*(J-1)
    print('17+17 and 17*17 verified by power identities on all four routes.')
    print('Inputs through t^14039, operations through X^27, outputs through t^9071.')


def reciprocal(y):
    """Newton inversion of a long unit in the original variable t."""
    assert y[0]==1
    z = [1]
    while len(z)<len(y):
        n = min(2*len(z),len(y))
        z += [0]*(n-len(z))
        z = mul(z,minus([2]+[0]*(n-1),mul(z,y[:n])))
    return z


def word_checks(seed,hs):
    """Build raw R directly, including coefficients outside the u lattice."""
    n = 27*14*27 + 1
    records = []
    for k,v in [(5,2),(6,1),(6,2),(7,1),(7,2)]:
        family = 'EF'[v-1]
        ell = 2**(k-1)
        a = (20-2*v)*ell-v
        w = '1210'+'10'*k+('1222011' if v==1 else '1101011')
        d,e = 648*ell,72*a
        x,h = ghost.raw(w,e+n-1,2)
        assert lead(x)==(d,-1) and lead(h)==(e,-1)
        A = [-c%3 for c in x[d:d+n]]
        B = [-c%3 for c in h[e:e+(n+8)//9]]
        top = adic.stretch(pw(B,ell),n,9)
        bot = mul(pw(A,a),adic.stretch(pw(seed,2*ell*v),n,27))
        raw = mul(top,reciprocal(bot))
        ref = adic.stretch(adic.encode(hs,ell*v,family),n,27)
        delta = lead(minus(raw,ref))[0]
        if delta<n:
            assert (family,k,delta) in [('F',5,3456),('E',6,6912)]
            print(f'{family}{k} first discrepancy at {delta}.')
            continue
        assert all(c==0 for i,c in enumerate(raw) if i%27)
        route,c = normalize([u[:len(raw[::27])] for u in hs],raw[::27])
        q = (e//72)*pow(d//648,-1,81) % 81
        assert route==family and list(c)==pw(ONE_X,q)
        records.append((q,c))
        print(f'{family}{k} agrees through {n-1}, q = {q} mod 81.')
    assert len(records)==3
    assert add(records[0][1],records[2][1])==records[1][1]
    for (q,c),(p,b) in product(records,repeat=2):
        assert list(add(c,b))==pw(ONE_X,(q+p)%81)
        assert list(multiply(c,b))==pw(ONE_X,q*p%81)
    print('9 ordered sums and 9 ordered products from genuine finite inputs.')


def collision_checks(hs):
    """F(k)+F(k+j)=E(k+j) in the even chart for odd j."""
    def power(y,a,b):
        return pw(y,(a*pow(b,-1,81))%81)
    render = renderer(hs)
    checks = 0
    for j in range(1,55):
        t = 2**j
        numerator, denominator = 2*t+1, 7*t
        p = numerator*pow(denominator,-1,81)%81
        if j%2==0:
            assert p%3==0
            continue
        assert p%3==1
        x,y,z = (adic.encode(hs,p,'F'),adic.encode(hs,p*t,'F'),
                 adic.encode(hs,p*t//2,'E'))
        cx,cy = normalize(hs,x)[1],normalize(hs,y)[1]
        assert render(add(cx,cy),'E')==tuple(z[:J])
        if j%3==1:
            # Eliminate the common series via the three square roots.
            a = power(x,denominator,2*numerator)
            b = power(y,denominator,2*numerator*t)
            neg = [(-s-u)%3 for s,u in zip(a,b)]
            assert power(neg,numerator*t,denominator)==z
            checks += 1
        if j==1:
            assert [x,y,z]==[power(hs[0],5,14),power(hs[1],5,7),power(hs[2],5,14)]
            assert power([(-s-u)%3 for s,u in zip(power(x,7,5),power(y,7,10))],5,7)==z
    print('Offsets 1..54: 27 odd sums, 27 even exclusions,',checks,'three-base identities.')
    k = 0
    levels = []
    for m in range(1,13):
        n = 3**m
        lifts = [0] if m==1 else [k+i*(2*n//9) for i in range(3)]
        good = [i for i in lifts if (14*pow(2,i,n)-5)%n==0]
        assert len(good)==1
        k = good[0]
        levels.append(k)
    assert levels[:9]==[0,0,6,6,114,114,600,600,600]
    print('Least nonnegative levels at precisions 3^1 to 3^12:',levels)
    # Compare at one higher precision by integer binomial coefficients.
    from math import comb
    def unit(q):
        return [comb(q%243,i)%3 for i in range(82)]
    c = [unit(a*pow(b,-1,243)) for a,b in [(255,16),(511,32),(1151,64)]]
    assert lead(minus(mul(c[0],c[1]),c[2]))==(81,-1)
    print('F6 + F7 versus E7: first normalized difference at X^81, coefficient -1.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--driver',default='./ghost')
    ap.add_argument('--words',action='store_true')
    ghost.args = ap.parse_args()
    seed,hs = adic.bases(8)
    assert hs==adic.bases(9)[1]
    check_all(hs)
    collision_checks(hs)
    if ghost.args.words:
        word_checks(seed,hs)
