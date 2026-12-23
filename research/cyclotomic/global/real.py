"""An integer interval computation of the real BSD quotient for E34."""
from math import isqrt, gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fricke import fourier
from vela.symbols import solve, symbol

D = 10**110


class I:
    """Encloses a real number in [l/D, h/D]. Inputs to arithmetic are intervals."""
    def __init__(self, l, h):
        assert l <= h
        self.l, self.h = l, h

    def __add__(self, b):
        return I(self.l+b.l, self.h+b.h)

    def __neg__(self):
        return I(-self.h, -self.l)

    def __sub__(self, b):
        return self + (-b)

    def __mul__(self, b):
        v = [a*c for a in (self.l,self.h) for c in (b.l,b.h)]
        return I(min(v)//D, -(-max(v)//D))

    def __truediv__(self, b):
        assert b.l > 0
        q = [(D*a,c) for a in (self.l,self.h) for c in (b.l,b.h)]
        return I(min(a//c for a,c in q), max(-(-a//c) for a,c in q))

    def sqrt(self):
        return I(isqrt(self.l*D), isqrt(self.h*D)+1)

    def __str__(self):
        k = D//10**33
        return f'[{self.l//k}, {-(-self.h//k)}] / 10^33'


def Z(n):
    return I(D*n, D*n)


def atan_inv(n):
    value = Z(0)
    for j in range(100):
        value += Z((-1)**j)/Z((2*j+1)*n**(2*j+1))
    return value + I(0,1)  # 5^-201 < 1/D


PI = Z(16)*atan_inv(5)-Z(4)*atan_inv(239)


def short_log(x):
    t = (x-Z(1))/(x+Z(1))
    assert t.l >= -1 and 3*t.h <= D+4
    t2, power, result = t*t, t, Z(0)
    for j in range(135):
        result += power/Z(2*j+1)
        power = power*t2
    return Z(2)*result + I(-1,1)


LN2 = short_log(Z(2))


def log(x):
    assert x.l > 0
    k = 0
    while x.l < D:
        x, k = x*Z(2), k-1
    while x.l >= 2*D:
        x, k = x/Z(2), k+1
    # The interval can straddle 2. Use monotonicity at its endpoints.
    def endpoint(a):
        if a >= 2*D:
            return short_log(I(a,a)/Z(2)) + LN2
        return short_log(I(a,a))
    return I(endpoint(x.l).l, endpoint(x.h).h) + Z(k)*LN2


def shifted(x, gamma=None):
    """E1(x) + gamma, or J(x) minus its integration constant."""
    assert 0 < x.l <= x.h <= 110*D
    lo = hi = D
    y = log(x)
    ans = -y if gamma is None else y*(gamma + y/Z(2))
    for j in range(1,514):
        lo, hi = lo*x.l//(D*j), -((-hi*x.h)//(D*j))
        term = I(lo//j, -(-hi//j))
        if gamma is not None:
            term = -term/Z(j)
        if j == 513:
            return ans + I(min(0,term.l),max(0,term.h))
        ans += term if j%2 else -term



def coefficients(bound):
    """Second coefficient source via point counts and Euler products."""
    a = [0]+[1]*bound
    for p in range(2,bound+1):
        if any(p%k==0 for k in range(2,isqrt(p)+1)):
            continue
        squares = {k*k%p for k in range(p)}
        if p in (2,17):
            for n in range(p,bound+1,p):
                a[n]=0
            continue
        vals = [(x*x-34**2)*x%p for x in range(p)]
        trace = p-sum(1 if t==0 else 2 if t in squares else 0 for t in vals)
        prev, cur, power = 1, trace, p
        while power<=bound:
            for k in range(1,bound//power+1):
                if k%p:
                    a[k*power] *= cur
            prev, cur = cur, trace*cur-p*prev
            power *= p
    assert a==list(fourier(bound))
    return a

def analytic():
    # Exact modular-symbol zero and Fricke sign, with N = 136^2.
    table = solve()
    assert symbol(table,0,1) == 0 and 2*symbol(table,1,9) == 16
    c = PI/Z(68)
    assert 22*c.l > D and 2200*c.h < 110*D
    tiny = I(0,-((-D*3**100)//(100*8**100)))
    gamma = shifted(Z(100)) - tiny
    C = tiny - shifted(Z(100),gamma)
    value = Z(0)
    for n,a in enumerate(coefficients(2200)):
        if a:
            value += Z(2*a)*(shifted(Z(n)*c,gamma)+C)/Z(n)
    # Tail <= 4/100 * exp(-100) / (1-exp(-1/22)) < (3/8)^100.
    e = -((-D*3**100)//8**100)
    return value + I(-e,e)


def height(a,b=1):
    # H(2S)=numerator of x(2S), coprime to 34.
    A, B = (a*a+34**2*b*b)**2, 4*a*b*(a*a-34**2*b*b)
    g = gcd(A,B)
    A, B = A//g, B//g
    assert A >= 34*B > 0 and gcd(A,34)==1
    t = Z(34*B)/Z(A)
    result = log(Z(A))/Z(4)
    for j in range(1,65):
        v = t*t
        s = Z(1)+v
        result += Z(2)*log(s)/Z(4**(j+1))
        t = Z(4)*t*(Z(1)-v)/(s*s)
        t = I(max(t.l,0), min(t.h,D))
    return result + I(0, -((-2*D)//(3*4**65)))


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    lead = analytic()
    a, b = Z(68).sqrt(), Z(34).sqrt()
    for _ in range(8):
        a, b = (a+b)/Z(2), (a*b).sqrt()
    period = Z(2)*PI/I(b.l,a.h)
    p, q, plus, minus = height(-2), height(-16), height(2178,49), height(162)
    check = plus+minus-Z(2)*(p+q)
    assert check.l <= 0 <= check.h
    mixed = (plus-minus)/Z(4)
    reg = p*q - mixed*mixed
    ratio = lead/(period*reg)
    for name, v in [('L2/2',lead), ('full period',period), ('height P',p),
                    ('height Q',q), ('mixed height',mixed), ('regulator',reg), ('ratio',ratio)]:
        print(name,v)
    assert D-D//10**30 < ratio.l <= ratio.h < D+D//10**30
    print('abs(ratio - 1) < 10^-30')


if __name__ == '__main__':
    main()
