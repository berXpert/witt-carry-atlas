"""Rational bounds for 17, using the field and residue degrees from fields.gp."""
from fractions import Fraction as Q
from math import factorial, isqrt, prod


def exp_interval(x):
    assert 0 <= x <= 9
    s = sum(x**k / factorial(k) for k in range(61))
    return s, s + 2*x**61 / factorial(61)


def constants():
    # Machin's formula, alternating truncations.
    def atan(q, n):
        return sum(Q((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n))
    assert Q('3.14') < 16*atan(5, 6) - 4*atan(239, 5)
    assert 16*atan(5, 5) - 4*atan(239, 6) < Q(22, 7)
    for n, a, b in [(2,'0.693','0.694'), (17,'2.83','2.84')]:
        assert exp_interval(Q(a))[1] < n < exp_interval(Q(b))[0]
    assert exp_interval(Q('3.22'))[1] < 8 * Q('3.14')
    assert exp_interval(Q('4.616'))[0] > 101
    assert sum(Q(1,i) for i in range(1,101)) - Q('4.616') > Q('0.57')
    assert exp_interval(Q('8.5'))[1] < 4920


def explicit_formula():
    b, degree = 17, 32*17**2
    lo, hi = (Q('3.14')/b)**2, (Q(22,7)/b)**2
    # I: first two Laplace terms, tail via midpoint convexity.
    I = hi/8
    for u in [Q(1,2),Q(3,2)]:
        I += hi/(u*(u*u+lo)) - 2*lo/(b*(u*u+hi)**2)
    J = 4*hi*(2+4920+1)/b/(Q(1,4)+lo)**2/degree
    P = (Q('2.77')/4 + Q('2.83')/Q('4.13'))*(1-hi*Q('2.84')**2/2)/16
    assert Q('4.13')**2 > 17
    assert I < Q('.205') and J < Q('.054') and P > Q('.073')
    assert (72*Q('.694')+23*Q('2.84'))/32 < Q('3.603')
    assert Q('.57')+Q('3.22')-I-J+P > Q('3.604')
    assert Q('.57')+Q('3.22')-I-J+P > (72*Q('.694')+23*Q('2.84'))/32
    print('Under GRH, the postulated extension violates the explicit formula.')


def inv_power(n):
    # Bracket n^(-4/3) using integer arithmetic.
    scale = 10**12
    low, high = 0, scale+1
    while high-low > 1:
        m = (high+low)//2
        if m**3 * n**4 <= scale**3:
            low = m
        else:
            high = m
    return Q(low, scale), Q(high, scale)


def class_bound():
    M = ((4/Q('3.14'))**16 * factorial(32) / 32**32
         * (isqrt(2**72 * 17**23)+1))
    primes = [q for q in range(2,48) if all(q%j for j in range(2,q))]
    zeta = sum(inv_power(n)[1] for n in range(1,65)) + Q(3,4)
    zeta *= prod(1-inv_power(q)[0] for q in primes)
    bound = zeta**32
    for q in primes:
        norms = {2:[16], 17:[17,17**4,17**4]}.get(q,[q**4]*8)
        bound /= prod(1-inv_power(n)[1] for n in norms)
    assert M**4 * bound**3 < 17**(17*3)
    print('Unconditional: h(L_17) < 17^17, hence dim Sha[17] <= 15.')


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    constants()
    class_bound()
    explicit_formula()
