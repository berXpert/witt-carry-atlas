"""Class-number certificate for the degree-32 CM point field at 17."""
import json
import subprocess
import sys
from fractions import Fraction
from functools import lru_cache
from math import factorial
from pathlib import Path

from flint import acb, acb_poly, arb, arb_mat, ctx


def require(value):
    if not value:
        raise ValueError("certificate check failed")


def character(a, b, j):
    """Exponent of the 16th root exp(2 pi i / 16), or None at a nonunit."""
    norm = a*a + b*b
    if j % 4:
        if norm % 2 == 0:
            return None
        if a % 2 == 0:
            a, b = -b, a
        if (a+b) % 4 != 1:
            a, b = -a, -b
    if j % 2:
        if norm % 17 == 0:
            return None
        if (norm % 8 in (3, 5)) != (pow(norm, 8, 17) == 16):
            a, b = -a, -b
    v = (a + 4*b) % 17
    if v:
        return j * [pow(3, i, 17) for i in range(16)].index(v) % 16
    return None


@lru_cache(None)
def siegel(x, y, m):
    # log |g| at i. Reflect x and y and swap axes before this call.
    pi = arb.pi()
    c = 2*(2*pi*x/m).cos()
    t = arb(y)/m
    q = (-2*pi).exp()
    result = -pi*(t*t-t+arb(1)/6)
    r, s = (-2*pi*t).exp(), (-2*pi*(1-t)).exp()
    for _ in range(50):
        result += ((1-r*c+r*r)*(1-s*c+s*s)).log()/2
        r, s = r*q, s*q
    return result + arb(0, "1e-120")


def derivative(j):
    m, u, v = (68, 68, 0) if j % 2 else ((34, 8, -2) if j % 4 else (17, 4, -1))
    weights = [arb(0) for _ in range(16)]
    count = 0
    for x in range(m):
        for y in range(m):
            a, b = u*x-v*y, v*x+u*y
            if a % m or b % m:
                continue
            count += 1
            e = character(a//m, b//m, j)
            if e is not None:
                r, s = sorted((min(x, m-x), min(y, m-y)))
                weights[e] += siegel(r, s, m)
    require(count == u*u+v*v)
    w = (acb(0, 1)*arb.pi()/8).exp()
    return abs(sum(w**e * c for e, c in enumerate(weights)))/2


def main():
    gp = sys.argv[1] if len(sys.argv) > 1 else "gp"
    output = subprocess.check_output([gp, "-fq", "-s", "320M", Path(__file__).with_name("units.gp")])
    p, d, units = json.loads(output)
    require(len(p) == 33 and len(units) == 15)
    print("degree 32, roots of unity 4, 15 units independent modulo 17 at 19381")
    ctx.prec = 1200
    roots = acb_poly(p).roots(tol=arb(2)**-1050)
    upper = [z for z in roots if z.imag > 0]
    require(len(upper) == 16)
    logs = [[2*(abs(acb_poly(u)(z))/d).log() for u in units] for z in upper[:-1]]
    reg = abs(arb_mat(logs).det())
    ctx.prec = 480
    hr = arb(1)
    for j in range(1, 9):
        value = derivative(j)
        print("j", j, "|L'(0)|", value.str(14))
        hr *= value if j == 8 else value**2
    ratio = reg/hr
    # Minkowski, pi>3 and zeta(2)<2. Separate 64/17 from I/h directly.
    bound = 10**39
    require(2**32 * Fraction(4, 3)**32 * Fraction(factorial(32), 32**32)**2
            * 2**72 * 17**23 < bound)
    require(abs(17*ratio-64) * bound < 1)
    print("regulator", reg.str(16), "hR", hr.str(16))
    print("I/h = 64/17, v17(h) = 1")


if __name__ == "__main__":
    main()
