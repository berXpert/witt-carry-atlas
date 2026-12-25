"""Independent checks of the digit monomial theorem, standard library."""
from itertools import product
from math import comb


def power(f, p, modulus):
    bound = len(f)**(p-1) * max(f)**p
    width = 1 + bound.bit_length() // 8
    z = int.from_bytes(b''.join(a.to_bytes(width, 'little') for a in f), 'little')
    data = (z**p).to_bytes(width*(p*(len(f)-1)+1), 'little')
    return [int.from_bytes(data[i:i+width], 'little') % modulus
            for i in range(0, len(data), width)]


def table(p, n):
    """Positive-degree part via integer ghosts modulo p^(n+2)."""
    modulus = p**(n+2)

    def visit(powers):
        j = len(powers)
        powers = [power(f, p, modulus) for f in powers]
        h = [0]*(p**j)  # t^(p^j) cancels
        for i, f in enumerate(powers):
            for k in range(1, min(len(f), len(h))):
                h[k] -= p**i * f[k]
        assert all(x % p**j == 0 for x in h)
        g = [(x // p**j) % modulus for x in h]
        if j == n+1:
            yield [x % p for x in g]
        else:
            for b in range(p):
                g[0] = b
                yield from visit(powers + [g])

    return list(visit([[1, 1]]))


def interpolate(p, n, rows):
    # Coefficient of X^a from sum over all evaluations, a > 0.
    for i in range(n):
        step = p**i
        for start in range(0, p**n, p*step):
            for j in range(start, start+step):
                values = rows[j:j+p*step:step]
                for a in range(1, p):
                    weights = [-pow(x, p-1-a, p) for x in range(p)]
                    rows[j+a*step] = [sum(w*x for w, x in zip(weights, col)) % p
                                      for col in zip(*values)]
    return rows


def predicted(p, alpha):
    m = len(alpha)+1
    if not any(alpha):
        return p**m-1, p-1
    r = next(i for i, a in enumerate(alpha, 1) if a)
    loss = 1+(p-1)*(m-r)+sum(a*(p**i-1) for i, a in enumerate(alpha, 1))
    b = alpha[r-1]
    c = -(comb(p, b)//p)*(-1)**(p-b)
    for b in alpha[r:]:
        c *= -comb(p-1, b)*(-1)**(p-1-b)
    return p**m-loss, c % p


if __name__ == '__main__':
    for p, last in [(2, 6), (3, 5), (5, 3), (7, 2)]:
        for n in range(last+1):
            rows = interpolate(p, n, table(p, n))
            degrees = set()
            for a, row in zip(product(range(p), repeat=n), rows):
                d = max(i for i, x in enumerate(row) if x)
                assert (d, row[d]) == predicted(p, a)
                degrees.add(d)
            assert len(degrees) == p**n
            print(p, n, len(degrees), min(degrees), max(degrees))
