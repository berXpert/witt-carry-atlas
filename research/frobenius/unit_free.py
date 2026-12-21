"""Centered one-step predictions. Only the index and the current U are inputs.

Sparse polynomials use absolute s exponents. Dense lists in tree_weights
use s^2, except for the two direct binomial rows, which use s.
"""
from math import comb, gcd

from nonlinear_audit import add, scale, shift
from signed_audit import predicted


def digits(n):
    if n < 0:
        raise ValueError("nonnegative index required")
    while n:
        n, d = divmod(n, 3)
        yield d


def pascal(j, q):
    row = {0: 1}
    for a, d in enumerate(digits(j+1)):
        row = {i+b*3**a: c*comb(d, b) % 3
               for i, c in row.items() for b in range(d+1)}
    return {q-q//3**i: c for i, c in row.items()}


def convolution(a, b, cap, mod):
    """Truncated product with carry-free integer packing."""
    n = min(cap, len(a)+len(b)-1)
    bound = min(n, len(a), len(b))*(mod-1)**2
    size = max(1, (bound.bit_length()+7)//8)

    def pack(poly):
        return int.from_bytes(b''.join(c.to_bytes(size, 'little') for c in poly[:n]), 'little')

    x = pack(a)
    y = x if a is b else pack(b)
    buf = ((x*y) & ((1 << (8*n*size))-1)).to_bytes(n*size, 'little')
    return [int.from_bytes(buf[i:i+size], 'little') % mod for i in range(0, n*size, size)]


def cube(a, cap, mod):
    return convolution(convolution(a, a, cap, mod), a, cap, mod)


def tree_weights(j):
    """Group identical subtrees of the forest sum by label, reducing after each full sum.

    The returned polynomial is the *unnormalized* signed single-root weight
    in s^2. Grouping computes the same information as the all-ones row.
    """
    m = j+1
    n = 6*m-1
    q = 3**(3*m-1)
    cap = 3*q
    source = [1, 1]
    powers = []
    for i in range(1, n+1):
        factor = 3**i
        source = cube(source, 2*cap, 3*factor)
        # Centered ghost numerator. Only even positive powers remain.
        row = [0] + [2*a for a in source[2::2]]
        for r, prior in enumerate(powers, 1):
            mod = 3**(i-r+1)
            z = cube(prior, cap, mod)
            powers[r-1] = z
            weight = 3**r
            for h in range(1, len(z)):
                row[h] -= weight * z[h]
        if any(a % factor for a in row):
            raise ArithmeticError('Nonintegral grouped tree sum')
        # -1 plus the variation, represented by residues modulo three.
        powers.append([2] + [(a//factor) % 3 for a in row[1:]])
    last = powers[-1]
    assert not any(last[1:q]) and last[q] == 2
    return [0] + [(-v) % 3 for v in last[1:]]


def multiply(stop, *polys):
    if stop <= 0:
        return {}
    # Work only on the common arithmetic progression of possible degrees.
    starts = [min(p, default=stop) for p in polys]
    offset = sum(starts)
    if offset >= stop:
        return {}
    stride = 0
    for p, start in zip(polys, starts):
        for i in p:
            stride = gcd(stride, i-start)
    stride = stride or 1
    cap = (stop-offset+stride-1)//stride
    out = [1]
    for p, start in zip(polys, starts):
        z = [0]*min(cap, (max(p)-start)//stride+1)
        for i, c in p.items():
            if i-start < cap*stride:
                z[(i-start)//stride] = c
        out = convolution(out, z, cap, 3)
    return {offset+i*stride: c for i, c in enumerate(out) if c}


def masks(j):
    """Forest power sums with baseline shifts handled via implicit offsets."""
    q = 3**(3*j+2)
    raw = tree_weights(j)
    coeffs = {}
    for count, width in ((14, 4), (19, 3), (11, 1), (2, 1)):
        # Keep the positive-degree part in s^2 with its base offset stored implicitly.
        cap = (width*q+1)//2
        base = raw[q:q+cap]
        out = [1]
        for d in digits(count):
            for _ in range(d):
                out = convolution(out, base, cap, 3)
            if len(base) > 1:
                nxt = [0]*min(cap, 3*len(base)-2)
                nxt[::3] = base[:len(nxt[::3])]
                base = nxt
        coeffs[count] = {6*i: c for i, c in enumerate(out) if c}
    return coeffs


def step(j, u):
    """From U below 5q return U_next below 15q, assuming the published transport."""
    if j < 0:
        raise ValueError('nonnegative index required')
    q = 3**(3*j+2)
    u = {i: c for i, c in u.items() if i < 5*q}
    return apply_masks(q, u, masks(j), 15*q)


def apply_masks(q, u, weights, stop):
    def term(m, sign, *fs):
        return scale(shift(multiply(stop-m*q, *fs), offset=m*q), sign)
    v, w = shift(u, 3), shift(u, 9)
    return add(predicted(u, stop), term(3, 1, weights[14], v, v),
               term(6, -1, weights[19], v), term(9, -1, w, v),
               term(12, 1, weights[11], w), term(12, -1, weights[2], w, v, v))


def short_step(j, u, residual=None, stop=None):
    """Elementary replacement. Default zero residual tests the sharp first error."""
    q = 3**(3*j+2)
    if stop is None:
        stop = 15*q
    if not 0 < stop <= 15*q:
        raise ValueError("unsupported cutoff")
    z = add(shift(pascal(j, q), 3), shift(add(u, residual or {}), offset=3*q))
    weights = {}
    for a in (14, 19, 11, 2):
        factors = [shift(z, 3**i) for i, d in enumerate(digits(a)) for _ in range(d)]
        weights[a] = multiply(stop-{14: 3, 19: 6, 11: 12, 2: 12}[a]*q, *factors)
    return apply_masks(q, u, weights, stop)


def early_residual(j):
    """First coefficients of the third rate, through degree 5B."""
    b = 3*9**j
    return add({b: 2, 3*b: (1-j) % 3, 5*b: 2})


def from_digits(trits, u):
    """Input least-significant digit first, encoding j+1, and a sparse U."""
    m = 0
    for d in reversed(list(trits)):
        if d not in (0, 1, 2):
            raise ValueError('expected ternary digits')
        m = 3*m+d
    return step(m-1, u)
