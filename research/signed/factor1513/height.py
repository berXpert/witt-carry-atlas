"""Paired Bernardi regulator audit. No modular symbols."""
from fractions import Fraction as Q
from math import comb, gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cyclotomic"))
from independent.regulator import log3, residue, unit_product

d = 1513
P, S = (Q(-1088), Q(34680)), (Q(-1225), Q(-31080))
U, V = (Q(65025,64), Q(52093695,512)), (Q(75650,49), Q(45783380,343))
k = 27
L = 31
M = 3**L
m = 3**k


def add(A, p, q):
    x, y = p
    u, v = q
    slope = (3*x*x+A)/(2*y) if p == q else (v-y)/(u-x)
    X = slope**2 - x - u
    return X, slope*(x-X)-y


def phi(T):
    x, y = T
    return x-d*d/x, y*(1+d*d/x**2)


def value(A, T, multiple):
    x,y = T
    assert y*y == x**3+A*x
    for _ in range(multiple.bit_length()-1):
        x,y = add(A,(x,y),(x,y))
    e = isqrt(x.denominator)
    assert e**2 == x.denominator and e**3 == y.denominator and e % 3 == 0
    assert gcd(gcd(3*x.numerator**2+A*e**4,2*y.numerator),2*d) == 1
    t = -x/y
    assert residue(t,M) % 3 == 0
    z = Q(residue(t,3**40))
    w = [comb(2*i,i)*A**i for i in range(17)]
    h = [1]+[Q(-w[i],2*(4*i-1)) for i in range(1,17)]
    logE = sum(v*z**(4*i+1)/(4*i+1) for i,v in enumerate(w))
    corr = sum(z**(4*i)/(4*i)*sum(h[j]*w[i-j] for j in range(i+1))
               for i in range(1,17))
    if A < 0:
        assert phi((x,y))[0].denominator == abs(x.numerator)*e*e
    return (residue(logE/multiple,M),
            residue(Q(2,multiple**2)*(log3(e/t,L)-corr),M))


def frobenius(A, j):
    u = (9**j-1)//4
    v = 3*u+1
    return (pow(residue(Q(-A,4),m),u-v,m)*unit_product(v,k)**2
            * pow(unit_product(2*v,k),-1,m)) % m


def run(A,p,q):
    pts = (p,q,add(A,p,q),add(A,p,(q[0],-q[1])))
    rows = [value(A,T,4) for T in pts]
    assert rows == [value(A,T,8) for T in pts]
    (l,a),(t,c),(plus,f),(minus,g) = rows
    assert (l+t-plus)%M == (l-t-minus)%M == (f+g-2*a-2*c)%M == 0
    b = (f-a-c)*pow(2,-1,M)%M
    Y = (a*c-b*b)%M
    Z = (2*b*l*t-a*t*t-c*l*l)%M
    assert Y%9 == Z%27 == 0 and Z
    unit = frobenius(A,13)
    assert unit == frobenius(A,14)
    x, y = Y//9, Z//27*pow(unit,-1,m)
    scale = pow(log3(Q(4),L)//3,-2,m)
    R = [(2*x+6*y)*scale%m,(2*x-2*y)*scale%m]
    return [l,t,a,b,c], [Y,Z], unit, R


def main():
    assert phi(P) == U and phi(S) == add(4*d*d,V,V)
    e = run(-d*d,P,S)
    h = run(4*d*d,U,V)
    assert e[1] == [h[1][0],2*h[1][1]%M] and e[2] == 2*h[2]%m
    assert e[3] == h[3]
    l,t,a,b,c = e[0]
    r,s,f,g,j = h[0]
    assert all(v % M == 0 for v in (r-l,2*s-t,f-2*a,g-b,2*j-c))
    print("log1, log2, B11, B12, B22 mod 3^31 =", [e[0],h[0]])
    print("raw regulators mod 3^31 =", [e[1],h[1]])
    print("F omega / (3 eta) mod 3^27 =", [e[2],h[2]])
    print("both signed regulators mod 3^27 =", e[3])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
