"""Rigorously enclose the six twisted central-value tests."""
import json
from pathlib import Path
from flint import acb, arb, ctx

ctx.prec = 192
B = 300000
P = 2**80


def check(d, q, M, W, R):
    assert M == 1535648*d*d and len(R) == q
    c = 2*arb.pi()/arb(M).sqrt()
    z = (-c).exp()
    assert W < P*z < W+1
    X = q*B
    y = (-c*B).exp()
    tail = arb(X).sqrt()*((1+arb(X).log())*((1-y)**-2-1)+2*y/(1-y)**3)
    err = 2*(tail + arb(q*B*(B+2))/P)
    assert err < arb(1)/10
    m = q//3
    root = (acb(0,2*arb.pi())/q).exp()
    lower = {1: [], -1: []}
    for j0 in range(1,m):
        if j0%3 == 0: continue
        chars = {s*pow(4,j,q)%q: root**(3*j*j0) for j in range(m) for s in (-1,1)}
        assert len(chars) == 2*m
        tau = sum(v*root**j for j,v in chars.items())
        S = sum(v*R[j-1]*(-c*j/q).exp() for j,v in chars.items())/P
        w = chars[M%q]*tau**2/q
        for sign in (1,-1):
            val = abs(S+sign*w*S.conjugate())
            assert val > err
            lower[sign].append(int(((val-err)*100000).floor().unique_fmpz()))
    print(d, q, len(lower[1]), min(lower[1]), min(lower[-1]))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    rows = [json.loads(s) for s in Path("sums.jsonl").read_text().splitlines()]
    assert [row[:2] for row in rows] == [[d,q] for d in (91,97) for q in (9,27,81)]
    print("d, conductor, primitive characters, 100000 times lower bound (+ and - signs)")
    for row in rows:
        check(*row)
