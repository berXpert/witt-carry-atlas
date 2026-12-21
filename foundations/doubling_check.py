"""Independent truncated integral ghost checks for the p >= 5 doubling law."""
from collections import Counter
from itertools import product
from math import comb


def multiply(x, y, modulus):
    result = [0] * len(x)
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y[:len(x)-i]):
                result[i+j] += a*b
    return tuple(a % modulus for a in result)


def power(x, exponent, modulus):
    result = (1,) + (0,) * (len(x)-1)
    while exponent:
        if exponent & 1:
            result = multiply(result, x, modulus)
        exponent >>= 1
        if exponent:
            x = multiply(x, x, modulus)
    return result


def check(p, n):
    # For n interior positions the readout index is n+1. Each division
    # consumes one digit of precision. Raising to p restores one.
    last = n+1
    degree = 2**n
    modulus = p**(last+1)
    counts = Counter()
    silent = 0

    def visit(prefix, powers):
        nonlocal silent
        i = len(prefix)
        ghost = [sum(p**j * pow(b, p**(i-j), modulus)
                     for j, b in enumerate(prefix))] + [0]*degree
        if p**i <= degree:
            ghost[p**i] += 1
        next_powers = []
        for j, old in enumerate(powers):
            raised = power(old, p, modulus)
            next_powers.append(raised)
            for k, v in enumerate(raised):
                ghost[k] -= p**j * v
        assert all(v % (p**i) == 0 for v in ghost)
        # The digit at i adds the constant b after the ghost division.
        delta = tuple((v % modulus)//(p**i) for v in ghost)
        assert delta[0] == 0
        if i < last:
            for b in range(p):
                visit(prefix+(b,), next_powers+[(b,)+delta[1:]])
            return
        first = next(((j, v % p) for j, v in enumerate(delta) if v % p), None)
        if prefix[0] == 0:
            assert first is None
            silent += p
            return
        k, a = 0, p-1
        for digit in prefix[1:]:
            if digit:
                k += 1
                a = a*a*pow(2*digit, -1, p) % p
        assert first == (2**k, a), (p, prefix, first, k, a)
        counts[k, a] += p

    visit((), [])
    assert silent == p**(n+1)
    assert sum(counts.values()) + silent == p**(n+2)
    for k in range(n+1):
        for a in range(1, p):
            expected = (p*(p-1) if a == p-1 else 0) if not k else p*comb(n, k)*(p-1)**k
            assert counts[k, a] == expected
    print(f"p={p}, length={n+2}, {p**(n+1)} prefixes, {silent} silent vectors")


def scalar_checks(p):
    for r in range(1, 7):
        n = p**r
        modulus = p**(r+2)
        for k in range(1, 2**(r+1)+1):
            u, v = comb(n*p, k), comb(n, k)
            for b in (-p-1, -p, -1, 0, 1, 2, p-1, p, 2*p+3):
                assert (u*pow(b, n*p-k, modulus) - p*v*pow(b, n-k, modulus)) % modulus == 0


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    for prime, limit in ((5, 4), (7, 3), (11, 2), (13, 2)):
        scalar_checks(prime)
        for length in range(limit+1):
            check(prime, length)
