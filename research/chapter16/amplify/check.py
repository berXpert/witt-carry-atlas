"""Finite seed, scalar and symbolic certificates, standard library only."""
from fractions import Fraction
from math import comb
from pathlib import Path
from runpy import run_path

T = run_path(str(Path(__file__).resolve().parents[1]/'transfer'/'check.py'))
rows, neg, square, order, limit = [T[k] for k in ('rows','neg','square','order','limit')]


def scalar():
    for b in (1,-1):
        def F(j,i):
            n=3**j
            return Fraction(comb(n,i)*b**((n-i)%2),n)
        def D(j,i):
            return F(j+1,i)-F(j,i)
        for j,stop in enumerate((10,15,30)):
            for k in range(1,stop):
                v=D(j+2,k)-(D(j,k//3) if k%3==0 else 0)
                expected={(0,9):Fraction(-1,3),(2,27):-1}.get((j,k),0)
                assert (v-expected).numerator%3==0


def symbolic():
    # In F3[X,Y,Z], reduce by Y²=Z−X³−X²Y+X⁴ using weight (2,3,8).
    # The relation never decreases weight. Truncate above weight 24.
    def put(out,i,j,k,v):
        if 2*i+3*j+8*k>24: return
        if j>=2:
            put(out,i,j-2,k+1,v)
            put(out,i+3,j-2,k,-v)
            put(out,i+2,j-1,k,-v)
            put(out,i+4,j-2,k,v)
        else:
            out[i,j,k]=(out.get((i,j,k),0)+v)%3
    class P(dict):
        def __add__(self,b):
            r=P(self)
            for e,v in b.items(): put(r,*e,v)
            return r
        def __neg__(self):return P({e:-v for e,v in self.items()})
        def __sub__(self,b):return self+(-b)
        def __mul__(self,b):
            r=P()
            for (i,j,k),v in self.items():
                for (a,c,d),u in b.items(): put(r,i+a,j+c,k+d,v*u)
            return r
        def __pow__(self,n):
            return self if n==1 else self*(self**(n-1))
    x,y,z=[P({e:1}) for e in [(1,0,0),(0,1,0),(0,0,1)]]
    p=y+x**2
    a=x**3-y**2+x**2*y+x**4+y**3
    b=p**3+p**4+p**5
    f=a**3-b**2+a**2*b+a**4-z**3-x**8*z
    assert not any(f.values())


def seed(w,m):
    z,v=w[:-1],w[:-2]
    r=54
    N=10*r
    def pair(s):
        _,a,b=next(rows(len(s),N,{s}))
        return [list(u)+[0]*(N-len(u)) for u in (a,b)]
    def add(a,b):return [(x+y)%3 for x,y in zip(a,b)]
    def mul(a,b):
        return [(x+y-z)%3 for x,y,z in zip(square(a,N),square(b,N),square(add(a,b),N))]
    def cub(a):return [a[i//3] if i%3==0 else 0 for i in range(N)]
    u,_=pair(v)
    x,y=pair(z)
    h,j=pair(z+'0')
    a,b=pair(w)
    assert [order(t) for t in (u,x,y,a,b)]==[r,2*r,3*r,3*r,6*r]
    assert order(add(b,[(int(w[-1])*t)%3 for t in square(a,N)]))==m
    assert y[:4*r]==cub(u)[:4*r]
    assert add(j,mul(mul(x,y),h))==add(cub(x),cub(y))
    L=[limit(z,1),limit(v,3)]
    assert L[0]>=18*r and L[1]>=30*r
    print(w,r,m,L)


if __name__=='__main__':
    scalar()
    symbolic()
    for w,m,q in [('122111111',426,411),('122211212',423,433)]:
        seed(w,m)
        seed(neg(w),q)
