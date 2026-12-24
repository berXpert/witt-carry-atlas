"""Certify the cubic specialization, in the basis 1, exp(2 pi i / 3)."""
import json
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 192
B = 500_000
P = 2**80


def period(d):
    # Bracket each real root by exact integer bisection at scale 2^100.
    scale = 2**100
    A = -363352 * (d * scale)**2
    C = 77839728 * (d * scale)**3

    def f(x):
        return x**3 + A*x + C

    def root(lo, hi):
        lo *= scale
        hi *= scale
        assert f(lo)*f(hi) < 0
        while hi-lo > 1:
            mid = (lo+hi)//2
            if f(lo)*f(mid) < 0:
                hi = mid
            else:
                lo = mid
        assert f(lo)*f(hi) < 0
        return arb(lo, 1)/scale

    u = root(-100000, 0)
    v = root(0, 30000)
    w = root(30000, 100000)
    return arb.pi() / (w-u).sqrt().agm((w-v).sqrt())


def check(d, M, witnesses, W, R):
    assert M == 1535648*d*d and len(R) == 9
    assert [l for l, _, _ in witnesses] == [2, 3, 5, 7, 11, 13, 17, 19, 37, 43, 67, 163]
    for l, p, a in witnesses:
        assert M % p and p != l and all((x*x-a*x+p) % l for x in range(l))
    c = 2*arb.pi()/arb(M).sqrt()
    assert W < P*(-c).exp() < W+1
    y = (-c*B).exp()
    X = arb(9*B)
    tail = X.sqrt()*((1+X.log())*((1-y)**-2-1)+2*y/(1-y)**3)
    err = 2*(tail + arb(9*B*(B+2))/P)
    z = (acb(0, 2*arb.pi())/9).exp()
    chi = {s*4**i % 9: z**(3*i) for i in range(3) for s in (-1, 1)}
    tau = sum(u*z**j for j, u in chi.items())
    S = sum(u*R[j-1]*(-c*j/9).exp() for j, u in chi.items())/P
    w = chi[M % 9]*tau**2/9
    omega = period(d)
    value = (S+w*S.conjugate())*tau.conjugate()/omega
    error = 3*err/omega
    assert error < arb(1)/1000
    a = value.real + value.imag/arb(3).sqrt()
    b = 2*value.imag/arb(3).sqrt()
    # Both coordinate linear forms have operator norm 2/sqrt(3) < 2.
    enclosing = arb(0, 2*error)
    a, b = [int((x+enclosing).unique_fmpz()) for x in (a, b)]
    norm = a*a-a*b+b*b
    assert norm > 0
    val = 0
    while norm % 3 == 0:
        norm //= 3
        val += 1
    assert (a,b,val) == {91:(432,432,6),97:(0,162,8)}[d]
    sha_lower = {91:0, 97:2}[d]
    sha_upper = val-2-4
    assert sha_upper == sha_lower
    print(d, a, b, val, 3**sha_lower, 3**sha_upper)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    rows = [json.loads(line) for line in Path("sums.jsonl").read_text().splitlines()]
    assert [row[0] for row in rows] == [91, 97]
    print("d, coefficients of 1 and zeta_3, pi-valuation, Sha lower and upper orders")
    for row in rows:
        check(*row)
