"""Exact two-series membership over F3 via the principal parts in X.

Use the depth-12 power_tree output and the fast_suffix executable.
"""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
from runpy import run_path

from crossing_pairs import traps
from gap_counts import read_tree
from opposite_stems import first, frob, ghosts, mul, residual, step, suffix
from overflow08 import require


def power(a, n, size):
    res = [1]+[0]*(size-1)
    while n:
        for _ in range(n % 3):
            res = mul(res, a, size)
        a = frob(a, 3, size)
        n //= 3
    return res


def split(m):
    j = 0
    while m % 3 == 0:
        m //= 3
        j += 1
    return m, j


# Polynomials in the inverse Frobenius Z are tuples, lowest degree first.
def poly(x):
    x = [t % 3 for t in x]
    while x and not x[-1]:
        x.pop()
    return tuple(x)


def sub(a,b):
    return poly((a[j] if j < len(a) else 0) - (b[j] if j < len(b) else 0)
                for j in range(max(len(a),len(b))))


def times(a,b):
    return poly(mul(a,b,len(a)+len(b)-1)) if a and b else ()


def divrem(a,b):
    require(b)
    quotient = [0]*max(0,len(a)-len(b)+1)
    while len(a) >= len(b):
        j = len(a)-len(b)
        quotient[j] = a[-1]*b[-1] % 3
        a = sub(a,(0,)*j+times(b,(quotient[j],)))
    return poly(quotient), a


def reduced(a,b):
    x,y = a,b
    while y:
        x,y = y,divrem(x,y)[1]
    p,d = divrem(a,x)[0],divrem(b,x)[0]
    require(d[0] != 0)
    return times(p,(d[0],)), times(d,(d[0],))


def rays(unit, pole, shift):
    out = {}
    for j,c in enumerate(unit[:pole]):
        if c:
            m,l = split(pole-j)
            require(shift >= l)
            row = out.setdefault(m,[0]*(shift+1))
            row[shift-l] = c
    return {m:poly(row) for m,row in out.items()}


def analyze(a,h,k):
    r = k//3
    require(3*r == k and first(a)[0] == k and first(h) == (5*r,3-int(a[k])))
    # S=T^-3, so S^(-5)=-h. Work after removing the leading monomial.
    y = [-int(t) % 3 for t in h[5*r:6*r]]
    x = list(map(int,a[k:k+r]))
    mod,shift = 1,0
    while mod <= 2*r:
        mod *= 3
        shift += 1
    s = power(y,(-pow(5,-1,mod)) % mod,r)
    # Correct the sign independently of the exponent used on the unit.
    if s[0] != y[0]:
        s = [(-t)%3 for t in s]
    require(mul(power(s,5,r),y,r) == [1]+[0]*(r-1))
    err = [(t-u)%3 for t,u in zip(mul(x,power(s,4,r),r),s)]
    # S^2 needs 2r coefficients, including those coming from the regular
    # part of S. Extend the unit before squaring.
    y2 = [-int(t)%3 for t in h[5*r:7*r]]
    require(len(y2) == 2*r)
    s2 = power(y2,2*((-pow(5,-1,mod)) % mod),2*r)
    require(s2[:r] == mul(s,s,r))
    R,L,M = rays(err,r,shift),rays(s2,2*r,shift),rays(s,r,shift)
    def det(V,W,i,j):
        return sub(times(V.get(i,()),W.get(j,())),times(V.get(j,()),W.get(i,())))
    i,j = split(2*r)[0],split(r)[0]
    delta = det(L,M,i,j)
    require(delta)
    p,q = det(R,M,i,j),det(L,R,i,j)
    rho = next((Fraction(3*j,r) for j,t in enumerate(err) if t),None)
    obstruction = {}
    for m in R.keys() | L.keys() | M.keys():
        diff = sub(sub(times(delta,R.get(m,())),times(p,L.get(m,()))),times(q,M.get(m,())))
        if diff:
            obstruction[m] = diff
    if obstruction:
        # Columns were all multiplied by Z^shift and the determinant
        # has valuation 2*(shift-v3(r)). Undo both common factors.
        adjust = 3*shift-2*split(r)[1]
        pole = max(m*Fraction(3)**(adjust-next(j for j,c in enumerate(row) if c))
                   for m,row in obstruction.items())
        theta = 3-3*pole/r
        require(rho is not None and 0 < rho <= theta < 3)
        return rho,None,theta
    return rho,(reduced(p,(0,)+delta),reduced(q,(0,)+delta)),None


def sequence(frac, n=16):
    p,d = frac
    out = []
    for j in range(n):
        x = p[j] if j < len(p) else 0
        out.append((x-sum(d[t]*out[j-t] for t in range(1,min(j+1,len(d))))) % 3)
    return tuple(out)


def update(pair,i,c,eps):
    """Rational formula, checked against fresh principal parts and series."""
    (p,d),(q,e) = pair
    L,B = eps*i,eps*c
    b = sub(d,times((0,-L),p))
    pn = sub(p,times((c,),b))
    u = p[0] if p else 0
    qn = sub(sub(times(q,d),times(times((-L,-L*u*u),p),e)),
             times((0,B),times(pn,e)))
    result = reduced(pn,b),reduced(qn,times(e,b))
    require(tuple(map(sequence,result)) == step(tuple(map(sequence,pair)),i,c,eps))
    return result


def run_batch(exe,batch):
    rows = ghosts(exe,[(v,3*k,2) for v,k in batch])
    for (v,k),(a,h) in zip(batch,rows):
        eps = 1 if first(a)[1] != first(h)[1] else -1
        if eps == -1:
            h = h.translate(str.maketrans('12','21'))
        record = analyze(a,h,k)
        if eps == 1:
            delta = residual(a,h,k)
            j = next((j for j,c in enumerate(delta) if c),k)
            require(j < k and 9*j <= 4*k)
            require(record[0] == (Fraction(9*j,k) if 3*j < k else None))
        yield v,eps,record


def audit(data,eps):
    by_length,types,edges,unexpected = Counter(),Counter(),Counter(),Counter()
    for v,(rho,pair,theta) in data.items():
        by_length[len(v),bool(pair)] += 1
        if pair:
            require((rho is None) == (not pair[0][0] and not pair[1][0]))
        else:
            unexpected[theta] += 1
        if v[:-2] not in data or '0' in v[-2:]:
            if pair:
                p = pair[0][0]
                u = p[0] if p else 0
                require(pair == ((poly((u,)),(1,)),(poly((0,-eps*u*u)),(1,))),v)
                types['constant' if u else 'zero'] += 1
            else:
                types['outside'] += 1
            continue
        _,parent,t = data[v[:-2]]
        require(bool(parent) == bool(pair) and t == theta,v)
        if pair:
            i,c = map(int,v[-2:])
            require(update(parent,i,c,eps) == pair and pair[0][0],v)
            edges['series'] += 1
        else:
            edges['obstruction'] += 1
    print('opposite' if eps == 1 else 'equal',len(data),'entries',types,'edges',edges)
    print('length, inside, outside',[(n,by_length[n,True],by_length[n,False]) for n in range(5,12)])
    print('first obstruction', {str(t):unexpected[t] for t in sorted(unexpected)})
    if eps == 1:
        require(types == dict(constant=245,zero=245,outside=278))
        require(edges == dict(series=776,obstruction=136))
        require(sum(rho in (1,2) and pair is None for rho,pair,t in data.values()) == 183)
        require(data['110101102'][2] == Fraction(1,3))
        require(data['110011021'][2] == Fraction(27,10))


def independent(exe):
    path = Path(__file__).resolve().parents[1]/'ternary/pairs/ghost.py'
    responses = run_path(str(path))['responses']
    for v,k,rho in [('110101102',108,Fraction(1,3)),('110011021',90,1),
                    ('110011022',90,Fraction(27,10)),('111112021',162,Fraction(10,9))]:
        a,z = list(responses(v,7*k//3))[-2:]
        h = [(y-x)%3 for x,y in zip(a,z)]
        A,H = next(ghosts(exe,[(v,7*k//3,2)]))
        require(a == list(map(int,A)) and h == list(map(int,H)))
        require(analyze(A,H,k)[0] == rho)
        t = 39*k+rho*k/9
        require(int(t) == t)
        for row, in ghosts(exe,[(suffix(v,b),int(t),1) for b in (1,2)]):
            require(first(row)[0] == t)
        print('Python and GMP agree',v,k,'both suffix orders',int(t))


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('tree',type=Path)
    cli.add_argument('ghost',type=Path)
    cli.add_argument('--jobs',type=int,default=1)
    args = cli.parse_args()
    exe = args.ghost.resolve()
    d = read_tree(args.tree)
    require(all(2*d[v+'0'] < 3*k for v,k in d.items()
                if len(v) < 11 and v.endswith(('1','2'))))
    crossing = [(v,k) for v,(k,e) in traps(d,11).items() if 3*e == 5*k]
    groups = [crossing[i:i+24] for i in range(0,len(crossing),24)]
    results = {1:{},-1:{}}
    with ThreadPoolExecutor(args.jobs) as pool:
        for batch in pool.map(lambda g:list(run_batch(exe,g)),groups):
            for v,eps,record in batch:
                results[eps][v] = record
    for eps,data in results.items():
        require(len(data) == 1680)
        audit(data,eps)
    independent(exe)


if __name__ == '__main__':
    main()
