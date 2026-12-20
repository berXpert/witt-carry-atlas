"""Test D_(j+2)(b,Z) - D_j(b,Z^3) using integer binomial coefficients."""
from argparse import ArgumentParser
from fractions import Fraction
from math import comb


def predicted(j):
    m, r = divmod(j, 3)
    return (9, 21, 27)[r]*9**m, Fraction(-1, 3 if r == 0 else 1)


def strip_three(n):
    assert n > 0
    e = 0
    while n % 3 == 0:
        e += 1
        n //= 3
    return e, n


def binomials(n, modulus):
    """Successive binom(n,k) mod modulus, k starting at one, then zeros."""
    v, unit = 0, 1
    for k in range(1, n+1):
        a, x = strip_three(n-k+1)
        b, y = strip_three(k)
        v += a-b
        assert v >= 0
        unit = unit*x*pow(y, -1, modulus) % modulus
        yield unit*3**v % modulus
    while True:
        yield 0


def check(j):
    # Scale the difference by 3^(j+3). One more power detects negligibility.
    scale = 3**(j+3)
    modulus = 3*scale
    top, expected = predicted(j)
    rows = [binomials(3**i, modulus) for i in range(j,j+4)]
    for l in range(1,top+1):
        n = next(rows[3])-3*next(rows[2])
        if l%3 == 0:
            n += 27*next(rows[0])-9*next(rows[1])
        if j <= 6:
            direct = comb(scale,l)-3*comb(scale//3,l)
            if l%3 == 0:
                direct += 27*comb(scale//27,l//3)-9*comb(scale//9,l//3)
            assert (n-direct)%modulus == 0, (j,l,n,direct)
        want = 0 if l < top else int(scale*expected)
        for b in (1,-1):
            # At l=3k the two sign exponents differ by an even integer.
            sign = 1 if l%2 else b
            assert (sign*n-want)%modulus == 0, (j,l,b,n,want)
    assert j < 3 or top > 3*2**(j+1)
    assert top >= (9 if j%2 == 0 else 18)*3**(j//2)
    print(j,top,expected)
    return 2*top


def weights(limit):
    # A power d=3^k and W=2^a 3^u have d/W=3^r/2^a for r=k-u.
    hits = []
    for r in range(1,limit+1):
        n = 3**r
        a = n.bit_length()-1
        if 9*2**a < 8*n and 6*n < 7*2**a:
            hits.append((r,a))
    print('Weight exclusions from the open interval, (r,a):', hits)
    return hits


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--through',type=int,default=14)
    args = parser.parse_args()
    if args.through < 0:
        parser.error('nonnegative row index required')
    print('j first_degree coefficient_representative')
    print('Signed coefficients checked',sum(check(j) for j in range(args.through+1)))
    assert weights(100) == [(14,22),(26,41),(55,87),(67,106),(79,125)]
