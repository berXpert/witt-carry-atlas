"""Precision certificates for the six first internal-zero misses."""
from pathlib import Path
from runpy import run_path
from functools import cache

T=run_path(str(Path(__file__).resolve().parents[1]/'transfer'/'check.py'))
rows,neg,square,order,cut=[T[k] for k in ('rows','neg','square','order','cut')]
N=3456
PREFIX='12220220'
LONG=['11122','11222','22111','22211']
SHORT=['12201','21102']

def mul(a,b):
    return [(x+y-z)%3 for x,y,z in zip(square(a,N),square(b,N),square(add(a,b),N))]

def add(*args):
    return [sum(s)%3 for s in zip(*args)]

def minus(a):
    return [(-x)%3 for x in a]

def cube(a):
    return [a[i//3] if i%3==0 else 0 for i in range(N)]

def od(f):
    return order(f+[1])

@cache
def depth(w):
    return order(next(rows(len(w),1100 if len(w)>11 else 500,{w}))[1])

def bound(w,j):
    n=len(w)
    terms=[min(cut(n+j),3**(n+j+1))]
    for i,b in enumerate(w):
        k=n-i-1+j
        terms.append((cut(k) if b!='0' else 3**(k+1))*depth(w[:i]))
    return min(terms)

def collect():
    requested=set()
    for s in LONG+SHORT:
        w=PREFIX+s
        z=w[:-1] if s in LONG else w
        requested.update([w,z,z+'0',w[:-2]])
    requested|={neg(w) for w in requested}
    table={}
    for n in (11,12,13,14):
        targets={w for w in requested if len(w)==n}
        for w,a,b in rows(n,N,targets):
            table[w]=list(a)+[0]*(N-len(a)),list(b)+[0]*(N-len(b))
        print('precision',N,'length',n,len(targets),flush=True)
    assert set(table)==requested
    return table

def verify(table):
    def residual(z):
        a,b=table[z]
        h,j=table[z+'0']
        return add(j,mul(mul(a,b),h),minus(cube(a)))
    F={}
    for s in LONG+SHORT:
        for side,w in enumerate([PREFIX+s,neg(PREFIX+s)]):
            a,b=table[w]
            u,_=table[w[:-2]]
            assert od(u)==324
            signs=[add(b,minus(square(a,N))),add(b,square(a,N))]
            p,m=map(od,signs)
            i=int(w[-1])-1
            F[s,side]=signs[1-i]
            d=972 if s in LONG else 648
            assert (od(a),od(b),min(p,m))==(d,2*d,2*d)
            if s in LONG:
                z=w[:-1]
                x,y=table[z]
                assert (od(x),od(y))==(648,972)
                assert od(add(y,minus(cube(u))))>=1296
                assert od(add(residual(z),minus(cube(y))))>=3240
                assert (bound(z,1),bound(w[:-2],3))==(6804,13122)
                assert od(F[s,side])==2484+18*side
            else:
                assert (bound(w,1),bound(w,2))==(6804,8748)
                assert od(add(residual(w),mul(cube(a),square(a,N))))==N
                F[s,side]=max(signs,key=od)
                assert od(F[s,side])==2124+6*side
            print(w,d,p,m,flush=True)
    for side in (0,1):
        for l in LONG:
            for s in SHORT:
                f,g=F[l,side][2430:],F[s,side][2106:]
                h=[g[k//3] if k%3==0 else 0 for k in range(len(f))]
                assert od(add(f,minus(h)))==108
                assert od(add(f,h))==54+18*side
                print(l,s,side,od(add(f,h)),od(add(f,minus(h))),flush=True)

if __name__=='__main__':
    verify(collect())
