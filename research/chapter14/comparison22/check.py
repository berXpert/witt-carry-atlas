"""Finite two-prime census. Uses exact integer arithmetic throughout the scan."""
from collections import Counter
import csv
from fractions import Fraction
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent


def A(x):
    return 27*x**8 - 18*x**4 + 24*x**2 - 1


def B(x):
    return 243*x**8 - 648*x**6 + 54*x**4 - 1


def roots(p):
    cells = {}
    for side, f in enumerate((B,A)):
        for r in range(p):
            if f(r) % p:
                continue
            u = pow(3*r, -1, p) if side else r
            assert B(u) % p == 0 and r not in cells
            assert ((1-3*r*r)**2*u*u - (1-3*u*u)**2*r*r) % p == 0
            lifts = [x for x in range(r, p*p, p) if f(x) % (p*p) == 0]
            assert len(lifts) == 1
            cells[r] = (side,u,lifts[0])
    assert {u for side,u,_ in cells.values() if side} == {u for side,u,_ in cells.values() if not side}
    # Enumerate primitive directions modulo p, then their lifts to p^2.
    none = sum(1 for m in range(p) for n in range(p) if (m or n)
               and (not n or m*pow(n,-1,p)%p not in cells)) * p*p
    assert none == p*p*(p-1)*(p+1-len(cells))
    for r, (side,u,bad) in cells.items():
        good = sum(1 for n in range(1,p) for m in range(r*n%p,p*p,p)
                   if (m-bad*n)%(p*p))
        # The count is unchanged on lifting n by multiples of p.
        assert good*p == p*(p-1)**2
    return cells


def labels():
    with (HERE/"labels.csv").open() as f:
        rows = [tuple(map(int,r)) for r in csv.reader(f)]
    ranks = {r[:4]:r[4] for r in rows}
    assert len(rows) == len(ranks) == 196
    with (HERE.parent/"comparison19/roots.csv").open() as f:
        archive = [tuple(map(int,r[:6])) for r in csv.reader(f)]
    for n in [13,103]:
        assert ranks == {r[1:5]:r[5] for r in archive if r[0] == n}
    return ranks


def local_models(window, ranks):
    total, full = [Fraction() for _ in range(3)], [Fraction() for _ in range(3)]
    for (b,c,r,s),rank in ranks.items():
        for j in range(3):
            w = Fraction(1)
            for p in (b,c):
                h = len(window[p])
                w *= (Fraction(p-1,p*(p+1-h)), Fraction(p-1,p*(p-h)),
                      Fraction((p-1)**2,p**3))[j]
            total[j] += w
            if rank == 4:
                full[j] += w
    print("primitive odds, fixed denominator, selected-cell mass")
    assert round(10**6*full[0]/total[0]) == 662578
    assert round(10**6*full[1]/total[1]) == 662114
    for a,b in zip(full,total):
        print(a/b, float(a/b))


def census(X, window, ranks, bad11, bad23):
    counts = Counter()
    used = set()
    for n in range(X+1,2*X+1):
        if gcd(n,1518) != 1:
            continue
        # Work in the single residue class for m/6 mod 253.
        low = (13*X)//6+1
        start = low+((4*pow(6*23,-1,11)*23 + 5*pow(6*11,-1,23)*11)*n-low)%253
        assert (6*start-4*n)%11 == (6*start-5*n)%23 == 0
        active = [(p,p*p,{u*n%p:(side,v,w*n%(p*p)) for u,(side,v,w) in C.items()})
                  for p,C in window.items() if n%p]
        for m in range(6*start,14*X+1,1518):
            if gcd(n,m)>1 or (m-bad11*n)%121==0 or (m-bad23*n)%529==0:
                continue
            counts["eligible"] += 1
            hits = []
            for p,square,lookup in active:
                root = lookup.get(m%p)
                if root is None:
                    continue
                side,u,bad = root
                if m%square == bad or len(hits)==2:
                    break
                hits.append((p,u,side))
            else:
                if len(hits)!=2:
                    continue
                (b,r,i),(c,s,j) = hits
                key = (b,c,r,s)
                used.add(key)
                counts[i+j] += 1
                counts["full",i+j] += ranks[key]==4
    split = [(counts["full",i],counts[i]) for i in range(3)]
    result = (counts["eligible"],sum(t for _,t in split),sum(u for u,_ in split))
    print(X, result, split, len(used))
    return result,split


if __name__ == "__main__":
    R = labels()
    window = {p:C for p in range(47,168)
              if all(p%d for d in range(2,int(p**.5)+1)) and (C:=roots(p))}
    assert len(window) == 8
    local_models(window,R)
    for X in (10000,30000,60000):
        result,split = census(X,window,R,roots(11)[4][2],roots(23)[5][2])
        assert result == {10000:(15318,1419,951),30000:(137752,12732,8471),
                          60000:(550692,50642,33495)}[X]
        if X == 60000:
            assert split == [(8390,12635),(16691,25288),(8414,12719)]
