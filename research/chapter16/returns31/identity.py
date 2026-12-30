"""Weighted polynomial identities for inserting one pair. Scale weights by six."""
from fractions import Fraction
from math import comb


def delta(j,i):
    def digit(r,k):
        return Fraction(comb(3**r,k),3**r)
    value = digit(j+3,i)-digit(j+2,i)
    if not i%3:
        value -= digit(j+1,i//3)-digit(j,i//3)
    return value


def scalar():
    for i in range(1,10):
        assert (delta(0,i)+(Fraction(1,3) if i==9 else 0)).numerator%3==0
    for i in range(1,36):
        assert (delta(2,i)+(i==27)).numerator%3==0


class Poly(dict):
    # Monomials are sorted tuples of the variables' weights. The weights
    # are distinct in each calculation. Drop all terms of weight >= cutoff.
    def __init__(self,p):
        if isinstance(p,int):
            p = {():p}
        super().__init__((k,v%3) for k,v in p.items() if v%3 and sum(k)<cutoff)

    def __add__(self,q):
        t = self.copy()
        for k,v in Poly(q).items():
            t[k] = t.get(k,0)+v
        return Poly(t)

    __radd__ = __add__

    def __neg__(self):
        return self*2

    def __sub__(self,q):
        return self+-q

    def __rsub__(self,q):
        return -self+q

    def __mul__(self,q):
        t = {}
        for x,v in self.items():
            for y,w in Poly(q).items():
                k = tuple(sorted(x+y))
                t[k] = t.get(k,0)+v*w
        return Poly(t)

    __rmul__ = __mul__

    def __pow__(self,n):
        return self**(n-1)*self if n else Poly(1)


def E(M,U,a,b,c,R):
    L = M*(a-b*(c+U)**2)+M**2+R
    return U**3+c*(L-L**2)+b*M**2*(c+U)**4


def check(start,a,long):
    global cutoff
    cutoff = 42
    M,U,W = [Poly({(w,):1}) for w in (6,3 if start else 2,18)]
    R = Poly({(9,):1}) if start else Poly(0)
    if long:
        tail = Poly({(12,):1})
        if start:
            R = M*U+a*U**3+tail
        else:
            M = U**3-a*U**4-U**5+tail
    c = -a if start else a
    L = M*(a-c*(c+U)**2)+M**2+R+W
    S = M**3*(1+L)
    V = ((c+U)**3+c*M**2*(c+U)**4+M**3)*(1+L-L**3)-c
    D = E(M,U,a,-c,c,R)
    new = E(S,V,-c,c,-c,0)
    if start:
        residual = new-D**3-M**4*(1+a*U)*D
    else:
        residual = new-D**3+M**3*(M+U**3)*D
    assert all(sum(k)>=(42 if long else 36) for k in residual)
    print('start' if start else 'continue',a,'cutoff',7 if long else 6,'verified')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    scalar()
    for start in (True,False):
        for a in (1,-1):
            for long in (False,True):
                check(start,a,long)
