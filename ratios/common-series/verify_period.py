"""Compare genuine earlier words with series propagated from a separate level-9 prefix."""
from argparse import ArgumentParser
from functools import lru_cache
import check as ghost
from check import mul, minus, pw, lead, unit
from period import order, threshold, depth

# Degree 10,499 is sufficient for the period-18 endpoint. Frobenius only needs
# the first 389 coefficients before raising to the 27th power.
N = 10500
W = (N+26)//27
ANCHOR = 9


def frob27(a):
    y = [0]*N
    y[::27] = a[:W]
    return y


def compare(a, b):
    u, v = a
    x, y = b
    return lead(minus(mul(u, y), mul(x, v)))


@lru_cache(None)
def early(k, family):
    # Full output from integer ghosts. No transport step on this side.
    ell = 2**(k-1)
    e = family == 'E'
    a = 18*ell-1 if e else 16*ell-2
    word = '1210'+'10'*k+('1222011' if e else '1101011')
    d = 648*ell
    b = 9*ell
    r, s = ghost.raw(word, 72*a+N-1, 2)
    assert lead(r) == (d, -1) and lead(s) == (72*a, -1)
    A = [-c % 3 for c in r[d:d+N]]
    B = [-c % 3 for c in s[72*a:]]
    x = unit('121010', 12, W)
    h = unit('121010110', 84, W)
    scale = 2*ell*(1 if e else 2)
    u = mul(pw(B, b), frob27(pw(x, 7*scale)))
    v = mul(pw(A, a), frob27(pw(h, scale)))
    assert lead(minus(u, v))[0] == depth(k, family)
    return u, v


@lru_cache(None)
def later(k, family):
    # Reconstruct from Z_9 and H_9. The order formula and sharp error
    # coefficients play no part in this calculation.
    assert k >= ANCHOR and W <= 12+(3 << ANCHOR)
    prefix = '1210'+'10'*ANCHOR
    m = 6 << ANCHOR
    X = unit(prefix, m, W)
    Y = unit(prefix+'110', 8*m-12, W)
    x = unit('121010', 12, W)
    h = unit('121010110', 84, W)
    den = pw(X, 8)
    steps = k-ANCHOR
    count = steps+int(family=='E')
    num = minus(Y, [0]*12+[count*c % 3 for c in den[:-12]])
    base = mul(num, pw(x, 7))
    exp = 2**(k-1)
    top = mul(pw(X, 2**steps), pw(base, exp))
    bottom = pw(mul(den, h), exp)
    power = 2 if family == 'E' else 4
    return frob27(pw(top, power)), frob27(pw(bottom, power))


def run():
    # Test the integer-only threshold routine, including an F cutoff later than E.
    for j in range(1,201):
        for v in 'EF':
            q = 3**(j+1)
            t = threshold(j, v)
            for k in range(1, t+5):
                assert (order(k, j, v) == q*depth(k, v)) == (k >= t)
    assert (threshold(20,'E'),threshold(20,'F')) == (35,36)
    print('shift,k,later_k,family,reconstructed_order,sign,formula_order,unclipped_target')
    for k in range(4,8):
        for v in 'EF':
            first = early(k, v)
            for j in (1,2):
                shift = 2*3**j
                n, c = compare(later(k+shift,v), first)
                assert c and n == order(k,j,v), (k,j,v,n,c,order(k,j,v))
                print(shift,k,k+shift,v,n,c,order(k,j,v),3**(j+1)*depth(k,v),
                      sep=',', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--driver', default='./ghost')
    ghost.args = parser.parse_args()
    run()
