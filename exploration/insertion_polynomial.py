"""Weighted defect for insertion of 10. Negating the inputs handles 20."""
from sympy import Poly, binomial, denom, numer, prod, symbols

x, j, u, v, c = symbols('x j u v c')


def red(f, limit):
    """Strict cutoff, weights doubled so the third variable has weight 9/2."""
    out = 0
    for powers, a in Poly(f, x, j, u, v, c).terms():
        if sum(i*w for i, w in zip(powers, (2, 6, 9, 18, 8))) >= 2*limit:
            continue
        r = int(numer(a))*pow(int(denom(a)), -1, 3) % 3
        out += (r if r != 2 else -1)*prod(z**i for z, i in zip((x, j, u, v, c), powers))
    return out


def delta(i, n):
    a = 3**i
    return sum((binomial(3*a, k)/(3*a)-binomial(a, k)/a)*x**k for k in range(1, n))


def block(a, b, g):
    return g + a**5 - a**7 - a**4*b - a**2*b - b**2 - a**6


def check(f, n):
    residual = red(f, n)
    if residual != 0:
        raise ArithmeticError(residual)


V = j-x**2
X = V+c
B = red(u-delta(1, 8)-V**3/3, 8)
J = red(v-delta(2, 12)+(V**3-X**3)/3, 12)
U = red(-delta(3, 16), 16)
check(B-V**2-delta(2, 8)-block(x, j, u), 8)
check(J.subs(c, B)+x**6, 8)
check(U-x**12-x**15, 16)
T = red(red(block(X, J, U), 16).subs(c, B), 16)
a = j-x**3
err = ((v-j**3)*(-j**2-j*x**2-u*x**2+x**6-x**4)
       - a**3*u*x**2 - a**2*x**9 + a**2*x**8
       + a*u*x**8 - a*u*x**6 - a*x**12 + u*x**10)
check(T-(x**8-x**9)*block(x, j, u)-err, 16)
print('Insertion defect verified below weight 16. Row 4 must be added separately.')
