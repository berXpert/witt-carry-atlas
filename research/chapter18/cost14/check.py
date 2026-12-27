"""Small exact seed and two weighted polynomial certificates."""
from fractions import Fraction
from math import comb
from pathlib import Path
from runpy import run_path

arc = run_path(str(Path(__file__).resolve().parents[1]/'arcs/check.py'))


def cost(j, b, k):
    def d(j, k):
        def f(n):
            return Fraction(comb(n,k)*b**(n-k),n) if k<=n else 0
        return f(3**(j+1))-f(3**j)
    return d(j+2,k) - (d(j,k//3) if k%3==0 else 0)


def scalar():
    for b in (1,-1):
        for j,n in enumerate([9,20,29]):
            for i in range(1,n+1):
                c = cost(j,b,i)
                if (j,i)==(0,9):
                    c += Fraction(1,3)
                if (j,i)==(2,27):
                    c += 1
                assert c.numerator%3==0
    assert (cost(0,-1,10)-1).numerator%3==0
    print('scalar checks',2*(9+20+29)+1)


class Poly(dict):
    """Monomial keys in a fixed weighted truncation."""
    def __add__(self,b):
        c=Poly(self)
        for k,x in b.items():
            c[k]=(c.get(k,0)+x)%3
            if not c[k]:
                del c[k]
        return c

    def __sub__(self,b):
        return self+b+b

    def __mul__(self,b):
        c=Poly()
        for u,x in self.items():
            for v,y in b.items():
                k=tuple(i+j for i,j in zip(u,v))
                if sum(a*d for a,d in zip(k,self.weights))<=self.cut:
                    c[k]=(c.get(k,0)+x*y)%3
                    if not c[k]:
                        del c[k]
        return c

    def __pow__(self,n):
        assert n>=1
        return self if n==1 else self*self**(n-1)

    @classmethod
    def variables(cls,limit,*weights):
        cls.weights,cls.cut=weights,limit
        return [cls({tuple(int(j==i) for j in range(len(weights))):1})
                for i in range(len(weights))]


def certificates():
    p,q=Poly.variables(433,18,45)
    l=q+p**2
    x=p**3-p**4+p**5+p**6-l**2
    y=l**3+l**4+p**9
    f=y-x**2
    u=f**3-x**7+x**5*f+x**3*f**2+x**8
    r=q**2-p**5
    assert u==q**3*r**3+p**16*q*r+p**14*q**2*(q**2+p**5)
    print('first certificate',len(u),'terms')

    x,f,t=Poly.variables(1297,54,126,486)
    l=f-x**2
    z=x**3-x**4+x**5+x**6
    u=l**3+l**4+(z-l**2)**2
    Poly.cut=433
    assert Poly({k:c for k,c in u.items() if sum(a*d for a,d in zip(k,Poly.weights))<=433}) == (
        f**3-x**7+x**5*f+x**3*f**2+x**8)
    Poly.cut=1297
    X=z+l**2
    W=l**3-l**4+t
    R=W-X**2
    v=R**3-R**4-(X**3+X**4+X**5+R**2)**2
    assert v==u**3-(f**3+x**7)*x**9*u+x**17*f**3-x**15*t
    print('second certificate',len(v),'terms')


def terms(a):
    return [(i,x) for i,x in enumerate(a) if x]


def check():
    scalar()
    certificates()
    small = arc['ghost_reader'](18)
    for w in ('2','21','211'):
        A,B=small(w)
        print('seed',w,terms(A[:13]),terms(B))
    pair = arc['ghost_reader'](1297)
    for e in '12':
        stem='2111'+e
        p,q=pair(stem)
        assert terms(p[:29])==[(18,1),(24,1),(27,1),(28,2)]
        assert terms(q[:56])==[(45,1),(51,1),(54,2)]
        u,v = stem+'21212',stem+'2122121'
        print(stem,terms(p[:29]),terms(q[:56]))
        for w,m in [(u,81),(v,243)]:
            A,B=pair(w[:-1])
            d=16*m//3+1
            h=10*m//3+1
            assert terms(pair(w)[0][:d+1])==[(d,2)]
            nc=next((i,c) for i,c in terms(A) if i%3)
            assert nc==(h,int(w[-1])*2%3)
            print(w,'delay',d,2,'A noncube',nc,'offsets',h,4*m+3,
                  'endpoint',132*m+h+4*m+3)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()
