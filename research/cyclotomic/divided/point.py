"""Normalized point representing the predicted E34 pairing. No analytic inputs."""
import argparse
from fractions import Fraction as F
from math import comb, factorial, isqrt

A = -1156
P, Q = (F(-2), F(48)), (F(-16), F(120))


def add(U, V):
    x, y = U
    u, v = V
    assert U == V or x != u
    slope = (v-y)/(u-x) if x != u else (3*x*x+A)/(2*y)
    z = slope*slope-x-u
    w = slope*(x-z)-y
    assert w*w == z**3 + A*z
    return z, w


def residue(a, m):
    return a.numerator * pow(a.denominator, -1, m) % m


def log_unit(a, digits):
    """Exact truncation for integral units via log(a^2)/2."""
    assert a % 3
    return sum(F((-1)**(j-1)*(a*a-1)**j, 2*j) for j in range(1,2*digits+1))


def height(U, digits):
    """Compute e(U)=log_E(U)/3 and H(U,U)=B(U)/3 in the s=1/sqrt(x) chart."""
    x, y = add(U, U)
    d = isqrt(x.denominator)
    assert d % 3 == 0 and d*d == x.denominator and y.denominator == d**3
    for p in (2, 17):
        assert d % p == 0 or x.numerator % p or y.numerator % p
    a = x.numerator
    t, b = -x/y, x**-2
    n = digits+1
    w = [comb(2*j,j)*289**j for j in range(n+1)]
    # sigma logarithmic derivative in the s chart, times s
    zeta = [F(-c,4*j-1) for j,c in enumerate(w)]
    s_over_t = (1+A*b)*sum(c*b**j for j,c in enumerate(w))
    log_over_s = sum(F(c,4*j+1)*b**j for j,c in enumerate(w))
    sigma = sum(b**j/(4*j) * sum(zeta[i]*w[j-i] for i in range(j+1))
                for j in range(1,n+1))
    e = t*s_over_t*log_over_s/6
    h = (log_unit(a,n)-2*sigma)/12
    return residue(e,3**digits), residue(h,3**digits)


def unit_factorial(n, digits):
    """Strip multiples of 3 and compute the remaining product by power sums."""
    m = 3**digits
    q, r = divmod(n,3)
    a = pow(2,q,m)
    for i in range(1,r+1):
        a = a*(3*q+i) % m
    sums = [q]
    exponent = 0
    for j in range(1,2*digits+1):
        num = q**(j+1) - sum(comb(j+1,i)*s for i,s in enumerate(sums))
        v, rem = divmod(num,j+1)
        assert rem == 0
        sums.append(v)
        factor = F((-1)**(j-1)*3**j*(1+2**j), j*2**j)
        exponent = (exponent + residue(factor,m)*v) % m
    assert exponent % 3 == 0
    answer = sum(F(exponent**j, factorial(j)) for j in range(2*digits+1))
    return a*residue(answer,m) % m


def frobenius(digits):
    m = 3**digits
    def trial(j):
        u = (9**j-1)//4
        v = 3*u+1
        return (pow(289,u-v,m)*unit_factorial(v,digits)**2
                *pow(unit_factorial(2*v,digits),-1,m)) % m
    for n in (0, 1, 2, 3, 20, 119, 608, 1027):
        prod = 1
        for j in range(1,n+1):
            if j % 3:
                prod = prod*j % m
        assert prod == unit_factorial(n,digits)
    c = trial(digits//2)
    assert c == trial(digits//2+1)
    return c


def compute(digits, details=None):
    m = 3**digits
    (l,a),(t,b),(plus,d),(minus,f) = [
        height(U,digits) for U in (P,Q,add(P,Q),add(P,(Q[0],-Q[1])))]
    assert (plus-l-t) % m == (minus-l+t) % m == (d+f-2*a-2*b) % m == 0
    h = (d-a-b)*pow(2,-1,m) % m
    lam = residue(log_unit(4,digits+1)/3,m)

    def e(U):
        return (l*U[0]+t*U[1]) % m

    def H(U,V):
        x,y = U
        z,w = V
        return (a*x*z+h*(x*w+y*z)+b*y*w) % m

    def mul(k,U):
        return tuple(k*x % m for x in U)

    strict = t, -l % m
    q = H(strict,strict)
    # Project an e=1 lift perpendicular to the strict kernel.
    v = pow(l,-1,m), 0
    correction = mul(H(v,strict)*pow(q,-1,m),strict)
    D = tuple((x-y) % m for x,y in zip(v,correction))
    assert e(D) == 1 and H(D,strict) == 0
    J = mul(8*q*pow(lam,-2,m),D)
    assert J == mul(8*pow(lam,-2,m),(b*l-h*t,a*t-h*l))
    det = (a*b-h*h) % m
    assert H(D,D)*q % m == det and det % 3
    # Check the intrinsic cofactor under integral basis changes and sublattices.
    for U,V in [((0,1),(1,0)), ((1,1),(1,2)), ((1,1),(1,-1)), ((3,0),(0,1))]:
        index = U[0]*V[1]-U[1]*V[0]
        i = H(V,V)*e(U)-H(U,V)*e(V)
        j = H(U,U)*e(V)-H(U,V)*e(U)
        X = tuple(i*u+j*v for u,v in zip(U,V))
        assert mul(8*pow(lam,-2,m),X) == mul(index**2,J)
    joint = 16*det*pow(lam,-2,m) % m
    print("precision", digits, "modulus", m)
    print("e",l,t,"H",a,h,b,"lambda",lam)
    print("strict",*strict,"q",q,"orthogonal lift",*D)
    print("J",*J,"e(J)",e(J))
    print("joint prediction A+ + 3 A-",joint)
    c = frobenius(digits)
    print("c_F",c)
    predicted = []
    for name,k in [("+",-3),("-",1)]:
        z = k*pow(c,-1,m) % m
        def shifted(U,V):
            return (H(U,V)+z*e(U)*e(V)) % m
        # Recompute the cofactor after changing the splitting.
        aa,hh,bb = a+z*l*l,h+z*l*t,b+z*t*t
        assert J == mul(8*pow(lam,-2,m),(bb*l-hh*t,aa*t-hh*l))
        value = shifted(J,D)*pow(2,-1,m) % m
        predicted.append(value)
        assert value == (4*(aa*bb-hh*hh)*pow(lam,-2,m)) % m
        print("predicted A"+name,value)
        if name == "+":
            assert value % 3
            tests = [(1,0),(0,1),(1,1),(1,-1),strict]
            rows = [shifted(J,U) for U in tests]
            assert rows == [2*e(U)*value % m for U in tests]
            print("predicted h2", -value % m)
            print("predicted C on P Q P+Q P-Q strict",*rows)
    assert (predicted[0]+3*predicted[1]) % m == joint
    print("predicted combined pairing on P",H(J,(1,0)))
    if details is not None:
        details.update({"eq": t, "H": (a,h,b), "lambda": lam, "J": J, "c_F": c})
    return l,H(J,(1,0)),predicted


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trits", type=int, default=54)
    args = parser.parse_args()
    if not __debug__ or args.trits < 1:
        parser.error("enable assertions and use positive precision")
    compute(args.trits)
