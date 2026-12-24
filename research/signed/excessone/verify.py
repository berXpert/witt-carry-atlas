"""Bound real modular symbol differences in 2 times the paired normalization."""
from pathlib import Path
import json
from math import comb
from flint import arb, ctx

ctx.prec = 192
P = 2**80
EXPECTED = {(602329208, 2): 4, (602329208, 3): 4,
            (232530200, 3): 6, (232530200, 4): 10}


def omega(a, b):
    assert a > 0 and b < 0
    disc = arb(a*a - 4*b).sqrt()
    # The three roots are (-a-disc)/2, 0 and (-a+disc)/2.
    return arb.pi() / disc.sqrt().agm(((disc-a)/2).sqrt())


def check_row(data, models):
    M, n, B, W, R = data
    c, d, ell, _, a, b, probes, traces = models[M]
    assert len(probes) == 2 and probes[0][1] != probes[1][1]
    assert [t[0] for t in traces] == [3,5,7,11,13,17,19,37,43,67,163]
    for r, p, t in traces:
        assert M % p and p != r and all((x*x-t*x+p) % r for x in range(r))
    m = 3**n
    q = 3*m
    assert len(R) == q and (B-1)**2 < 16*M < B*B
    pi2 = 2*arb.pi()
    z = pi2 / arb(M).sqrt()
    assert W < P*(-z).exp() < W+1
    unit = (-z/q).exp()
    period = omega(a,b)
    error = (2*(-z*B).exp()/(1-unit) + arb(q*B*(2*B+2))/P)*8/period
    assert error < arb(1)/10
    coefs = [r*unit**i/P for i,r in enumerate(R,1)]
    cos = [(pi2*i/q).cos() for i in range(q)]

    def primitive(t):
        u = -pow(t*M, -1, q)
        return sum(v*(cos[t*i % q]+cos[u*i % q]) for i,v in enumerate(coefs,1))

    base = primitive(1)
    row = [int((2*(primitive(pow(4,j,q))-base)/period
                + arb(0, error)).unique_fmpz()) for j in range(m)]
    values = [sum(comb(i,k)*val for i,val in enumerate(row)) % 3 for k in range(m)]
    raw = next(i for i,v in enumerate(values) if v)
    opp = (m - 2 + (-1)**n)//4
    assert raw < m-1 and raw - opp == EXPECTED[M,n]
    h = 1
    while (ell**2-1)%(9*h)==0:
        h *= 3
    print("M n H raw unit precision degree excess", M, n, h, raw,
          values[raw], m-1-opp, raw-opp, raw-opp-h)
    print("twice paired row differences", *row)


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("enable assertions")
    data = [json.loads(line) for line in Path(__file__).with_name("data.jsonl").read_text().splitlines()]
    models = {r[3]:r for r in data[:2]}
    assert [(r[0],r[1]) for r in data[2:]] == list(EXPECTED)
    for r in data[2:]:
        check_row(r, models)
