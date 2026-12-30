"""Check the intersection code against explicit spans of small ternary examples."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from random import Random

from audit import obstruction, spaces


def span(rows):
    return {tuple(sum(a*b for a, b in zip(c, w)) % 3 for c in zip(*rows))
            for w in product(range(3), repeat=len(rows))}


def check(u, v):
    with redirect_stdout(StringIO()):
        dims = spaces(u, v)
        obstruction(u, v, dims)
    a, b = span(u), span(v)
    assert tuple(3**d for d in dims) == (len(a), len(b), len(span(u+v)), len(a & b))


if __name__ == '__main__':
    assert __debug__
    for pair in product(range(3), repeat=6):
        check([bytes(pair[:3])], [bytes(pair[3:])])
    rng = Random(1655)
    for _ in range(100):
        x = [bytes(rng.randrange(3) for _ in range(3)) for _ in range(4)]
        check(x[:2], x[2:])
    print('729 single-row pairs and 100 two-row pairs at width three passed')
