"""Exact symbolic checks for signed insertion, including degree 16m.

Normalize the digit to +1. The ghost bounds and their transport are
mathematical hypotheses, not statements checked by this polynomial program.
"""
from sympy import Poly, binomial, denom, numer, prod, symbols

x, j, g, v, c = symbols('x j g v c')
variables = x, j, g, v, c


def delta(i, stop):
    n = 3**i
    return sum((binomial(3*n, k)/(3*n)-binomial(n, k)/n)*x**k for k in range(1, stop))


def reducer(weights):
    def cut(f, stop):
        out = 0
        for exps, a in Poly(f, *variables).terms():
            if sum(i*w for i, w in zip(exps, weights)) >= stop:
                continue
            # A pole here would signal that a divided power was reduced too early.
            r = int(numer(a))*pow(int(denom(a)), -1, 3) % 3
            out += (r if r != 2 else -1)*prod(z**i for z, i in zip(variables, exps))
        return out
    return cut


def require_zero(f):
    if f != 0:
        raise ArithmeticError(f)


def block(x, j, g):
    return g+x**5-x**7-x**4*j-x**2*j-j**2-x**6


def next_block(cut, j, v, stop):
    """At the endpoint take j=x^3+delta and v=j^3+epsilon."""
    V = j-x**2
    B = cut(g+j**3/3-delta(1, 9)-V**3/3, stop-8)
    require_zero(cut(B-(g+x**4+x**5-x**7-x**8+x**2*j**2-x**4*j), stop-8))
    X = V+c
    # Substitute B before dividing its cube at degree 12.
    cube = B**3 if stop == 17 else c**3
    J = cut(v-delta(2, 13)-V**2*c-V*c**2-cube/3, stop-4)
    U = cut(-delta(3, 17), stop)
    require_zero(cut(U-x**12-x**15, stop))
    # Add ghost 4 separately. Ghost 5 and the remaining terms are later.
    T = block(X, J, U)
    if stop == 17:
        T += X**2*J**2
    return cut(cut(T, stop).subs(c, B), stop)


# Low j. j has order strictly above 2 and below 3, g and v above 6.
# After replacing v by j^3, retain all terms of base weight <=12.
low = reducer((1, 2, 6, 6, 4))
T = next_block(low, j, v, 13)
require_zero(low(T.subs(v, j**3) - (j**6+j**4*x**4-j*x**10), 13))
# Every v coefficient below weight 13 has multiplier of weight at least 4.
require_zero(low(T-T.subs(v, 0), 10))

# Ordinary j. Allow g right down to weight 4.
mid = reducer((1, 3, 4, 9, 4))
T = next_block(mid, j, v, 16)
a = j-x**3
err = ((v-j**3)*(-j**2-j*x**2-g*x**2+x**6-x**4)
       - a**3*g*x**2-a**2*x**9+a**2*x**8+a*g*x**8-a*g*x**6-a*x**12+g*x**10)
require_zero(mid(T-(x**8-x**9)*block(x, j, g)-err, 16))

# Endpoint. The symbols j and v now stand for j_actual-x^3 and v_actual-j_actual^3.
high = reducer((1, 4, 6, 12, 4))
y = x**3+j
T = next_block(high, y, y**3+v, 17)
Y = high(block(x, y, g)+x**2*y**2, 9)
R = j**2*x**8-j*g*x**6-j*x**12+g*x**10-v*x**4+x**16
require_zero(high(T-(x**8-x**9)*Y-R, 17))
print('Low j, ordinary j and the inclusive endpoint identity passed.')
