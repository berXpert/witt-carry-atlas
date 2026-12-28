"""Independent reverse enumeration through the proposed minimum, standard library only."""
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def prime(x):
    return x > 5 and all(x % d for d in range(2, isqrt(x)+1))


cap = 8533889103720620666
limit = cap * 729**2 * 72
# Tabulate roots mod 729 instead of solving for p for each n.
roots = [[] for _ in range(729)]
for a in range(729):
    roots[-16*a*a % 729].append(a)
hits = []
for ell in range(13, 192, 8):
    if not prime(ell) or ell % 5 not in (2,3) or (ell*ell-1) % 9 == 0:
        continue
    for p in range(7, 5867):
        m = ell**3*p
        if m % 8 != 7 or p == ell or not prime(p):
            continue
        for n in roots[m % 729]:
            while 2*ell*p*(m+16*n*n)**2*(m+25*n*n) <= limit:
                if gcd(n, 6*ell) == 1:
                    q, rem = divmod(m+16*n*n, 729)
                    r, rem2 = divmod(m+25*n*n, 72)
                    assert rem == rem2 == 0
                    if len({ell,p,q,r}) == 4 and prime(q) and prime(r):
                        hits.append((2*ell*p*q*q*r,ell,p,n,q,r))
                n += 729
assert 2*192**10*7**4 > limit and 2*13**10*5867**4 > limit
assert hits == [(cap,13,227,1423,45127,710027)]
print("Reverse enumeration", hits)
