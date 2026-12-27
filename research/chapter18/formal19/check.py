"""Finite check of the inputs to Delay19.noPrefix and withPrefix."""
import sys
from subprocess import check_output

N = 3890
if not __debug__:
    raise RuntimeError("enable assertions")


def mul(p, q):
    out = [0] * N
    right = [(j, b) for j, b in enumerate(q) if b]
    for i, a in enumerate(p):
        if a:
            for j, b in right:
                if i+j >= N:
                    break
                out[i+j] += a*b
    return [c % 3 for c in out]


def predict(p, q):
    p2 = mul(p, p)
    p3 = mul(p2, p)
    p4 = mul(p3, p)
    p5 = mul(p4, p)
    y = [(a+b) % 3 for a, b in zip(q, p2)]
    y2 = mul(y, y)
    x = [(a-b+c-d) % 3 for a, b, c, d in zip(p3, p4, p5, y2)]
    return [(a+b+c) % 3 for a, b, c in zip(mul(y2, y), mul(y2, y2), mul(x, x))]


for z, first in enumerate((3889, 3807)):
    word = "0"*z+"21111212211"
    a, b = check_output([sys.argv[1]], input=f"{word} 1459 2\n", text=True).split()
    assert len(a) == len(b) == 1460 and set(a+b) <= set("012")
    res = predict(list(map(int, a[:974])), list(map(int, b)))
    terms = [(i, c) for i, c in enumerate(res) if c]
    assert terms[0] == (first, 2)
    assert [(i, c) for i, c in terms if i % 3] == [(3889, 2)]
    print(word, terms)
