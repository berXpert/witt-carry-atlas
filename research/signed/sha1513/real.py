"""Enclose the classical rank-two quotient independently of PARI, using python-flint."""
from fractions import Fraction as F
from math import gcd, isqrt
from flint import arb, arb_poly, ctx, fmpz_poly

D = 1513
P = F(-1088), F(34680)
Q = F(-1225), F(-31080)
ctx.prec = 420


def add(P1, P2):
    x, y = P1
    u, v = P2
    m = (3*x*x-D*D)/(2*y) if P1 == P2 else (v-y)/(u-x)
    X = m*m-x-u
    Y = m*(x-X)-y
    assert Y**2 == X**3-D*D*X
    return X, Y


def height(T, steps=80):
    x, y = T
    assert y*y == x**3-D*D*x
    U = add(T,T)
    a = add(U,U)[0]
    A, B = a.numerator, a.denominator
    assert A > D*B and gcd(A, D)==1 and (A+B)%2
    z = arb(D*B)/A
    s = arb(A).log()
    for k in range(1, steps+1):
        s += 2*(1+z*z).log()/4**k
        z = 4*z*(1-z*z)/(1+z*z)**2
    return (s+arb(0,1)/4**steps)/16


def coefficients(limit):
    # Euler's pentagonal series in q^4 and q^8, then quadratic twist.
    n = (limit-1)//4
    def product(step):
        c = [1]+[0]*n
        for j in range(1,isqrt(n)+2):
            for k in (3*j-1,3*j+1):
                i = step*j*k//2
                if i <= n:
                    c[i] = (-1)**j
        return fmpz_poly(c)
    h = (product(1)*product(2)).truncate(n+1)
    form = (h*h).truncate(n+1)
    for j in range(n+1):
        k = 4*j+1
        a = int(form[j])
        if a and gcd(k,D)==1:
            if (pow(k,8,17)==1) != (pow(k,44,89)==1):
                a = -a
            yield k, a


def leading(limit=125000, order=440, error="1e-35"):
    c = 2*arb.pi()/arb(32*D*D).sqrt()
    b = [0]
    t = 1
    for j in range(1,order+1):
        t *= -j
        b.append(arb(1)/(t*j*j))
    poly = arb_poly(b)
    zmax = limit*c
    assert zmax < order
    remainder = zmax**(order+1)/(abs(t)*(order+1)**3)
    pi2 = arb.pi()**2/6
    euler = arb.const_euler()
    total = arb(0)
    for k, ak in coefficients(limit):
        z = c*k
        w = ((z.log()+euler)**2+pi2)/2 + poly(z)
        total += 2*ak*w/k
    assert zmax > 1
    tail = 4*(-c*(limit+1)).exp()/(1-(-c).exp())
    assert tail+4*limit*remainder < arb(error)
    return total + arb("0 +/- "+error)


def main(deep=False):
    if deep:
        ctx.prec = 900
    a, b, s, t = map(lambda T: height(T, 180 if deep else 80),(P,Q,add(P,Q),add(P,(Q[0],-Q[1]))))
    assert (s+t-2*(a+b)).contains(0)
    reg = a*b-((s-t)/4)**2
    period = (arb(1)/4).gamma()*arb.pi().sqrt()/(2*arb(D).sqrt()*(arb(3)/4).gamma())
    L = leading(310000, 1050, "1e-89") if deep else leading()
    ratio = L/(period*reg)
    for name, v in [("least period",period),("regulator",reg),("L''(1)/2",L),
                    ("least-period ratio",ratio),("BSD quotient",ratio/4)]:
        print(name, v.str(90 if deep else 36))
    assert reg > 0 and L > 0
    assert ratio.contains(16) and abs(ratio-16) < arb("1e-88" if deep else "1e-34")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("keep assertions enabled")
    main()
