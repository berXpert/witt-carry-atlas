"""Symbolic truncated-polynomial checks for the Frobenius entrance note.

Uses SymPy. Ghost precision, safety, and reachability are separate arguments.
"""
from sympy import Poly, prod, symbols


def window(variables, weights):
    def cut(f, n):
        return sum(int(c)*prod(v**e for v, e in zip(variables, powers))
                   for powers, c in Poly(f, *variables, modulus=3).terms()
                   if sum(w*e for w, e in zip(weights, powers)) < n)
    return cut


def four(b):
    z, K, g = symbols('z K g')
    cut = window((z, K, g), (1, 4, 6))
    j = z**3+K
    s = j+b*z**2
    P = cut(g-b*z**4+z**5-z**7+b*z**8-b*z**2*j**2-z**4*j-b*s**2, 10)
    H = cut(s**3-b*z**10+z**11+b*s**4+s**5, 12)
    T = cut(H-b*P**2, 12)
    X = cut(cut(P**3, 18)-b*cut(H**2, 18)-cut(P**2*H, 18), 18)
    Y = cut(cut(T**3, 27)+b*cut(T**4, 27), 27)
    assert cut(Y-b*z**18-b*z**24, 27) == 0
    a, F, L = symbols('a F L')
    h = -b*a**2+F
    val = X.subs({g: h**3, K: L-a*h*z-h**3}).subs(z, a+h)
    down = window((a, F, L), (1, 3, 5))
    assert down(val-a**14*F+a**12*L, 18) == 0
    return X


def transfer(tau):
    A, F, E = symbols('A F E')
    cut = window((A, F, E), (1, 2, 6))
    H = tau*A**2+F
    z = A+H
    j = A**3-A**5+E-A*H*z
    f = H**3+z**5-z**7-z**4*j-z**2*j+tau*j**2
    assert cut(f-A**4*(1+tau*A)*F-F**3, 8) == 0


if __name__ == '__main__':
    for sign in (1, -1):
        print('sign', sign, 'source A', four(sign))
        transfer(sign)
    print('Both source windows and both transfer identities passed')
