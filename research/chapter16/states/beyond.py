"""Propagate two fixed-width windows. None denotes a lower bound."""
from mode import reading


def step(profile, p, q):
    alpha, b, a, z = profile
    r = (b-p)%3
    x, y = [], []
    for j, (u, v) in enumerate(zip(a, z, strict=True)):
        t = alpha*((p-q*r*r)*u+q*r*v)
        x.append(((0 if j%3 else a[j//3])+t)%3)
        y.append(((0 if j%3 else z[j//3])+r*t)%3)
    return alpha, r, x, y


def resolve(w, seeds, n):
    assert len(w) >= n
    b, d, m = reading(w)
    if m:
        return b, d, m
    profile = seeds[w[:n]]
    for p, q in zip(map(int, w[n::2]), map(int, w[n+1::2])):
        profile = step(profile, p, q)
    assert profile[1] == b
    return b, d, next((5*d//2+j for j, x in enumerate(profile[3]) if x), None)
