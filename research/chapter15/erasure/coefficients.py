"""Integral Witt ghosts for whole responses and short reversals, with exact packing."""


def indices(p, m):
    return tuple(p**(m+1) - p**i - (p-1)*(m+1-i) for i in range(1, m+1))


def multiply(a, b, modulus, limit):
    bound = min(len(a), len(b))*(modulus-1)**2
    width = (bound.bit_length()+7)//8

    def pack(f):
        return int.from_bytes(b''.join(x.to_bytes(width, "little") for x in f), "little")

    x = pack(a)
    size = min(limit, len(a)+len(b)-1)
    raw = x*(x if a is b else pack(b))
    raw = (raw & ((1 << (8*width*size))-1)).to_bytes(width*size, "little")
    return [int.from_bytes(raw[i:i+width], "little") % modulus
            for i in range(0, len(raw), width)]


def power(f, exponent, modulus, limit):
    if exponent == 1:
        return f
    g = power(f, exponent//2, modulus, limit)
    g = multiply(g, g, modulus, limit)
    return multiply(g, f, modulus, limit) if exponent % 2 else g


def ghosts(p, n, digits, reverse_limit=None, alphabet=None):
    """Yield (level, input prefix, response). Zero-extend after 'digits'.

    Whole responses are in ascending t degree. Reversed rows start at u^0
    with endpoint p^k. Every reported row has zero terminal input.
    """
    modulus = p**(n+1)
    if alphabet is None:
        alphabet = range(p)

    def visit(word, previous):
        k = len(previous)
        q = p**k
        size = reverse_limit or q+1
        h = [0]*size
        head, tail = (0, q) if reverse_limit else (q, 0)
        h[head] = 1
        if tail < size:
            h[tail] = sum(p**i*pow(a, p**(k-i), modulus)
                          for i, a in enumerate((1,)+word))
        current = []
        for i, f in enumerate(previous):
            weight = p**i
            g = power(f, p, modulus//weight, size)
            current.append(g)
            for j, x in enumerate(g):
                h[j] -= weight*x
        assert all(x % q == 0 for x in h)
        row = [(x % modulus)//q for x in h]
        assert row[head] == 0
        if tail < size:
            assert row[tail] == 0
        if not reverse_limit:
            row.pop()
        assert row[1 if reverse_limit else -1] % p == p-1
        if k > digits:
            yield k, word, bytes(x % p for x in row)
        if k < n:
            for a in alphabet if k <= digits else (0,):
                child = row.copy()
                if tail < size:
                    child[tail] = a
                yield from visit(word+(a,) if k <= digits else word, current+[child])

    yield from visit((), [[1, 1]])


def responses(p, m):
    return {w: f for k, w, f in ghosts(p, m+1, m)}
