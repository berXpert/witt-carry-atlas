"""Read the scan.gp rows and split observed count errors by pair and root."""
from collections import defaultdict
from csv import reader
from pathlib import Path
from math import fsum, isclose

BASE = {13: 35.61576562720535, 103: 38.20914661947759}
# Trials and hits in rank 2, rank 4 order.
ARCHIVE = {
    (13, 3): (23024, 47371, 53, 75),
    (13, 20): (153509, 315868, 248, 458),
    (103, 3): (7677, 15797, 21, 26),
    (103, 20): (51175, 105304, 71, 148),
}


def roots(p):
    return {x for x in range(p) if (243*x**8-648*x**6+54*x**4-1) % p == 0}


def report(n, bound, data):
    eligible = {p: roots(p) for p in range(47, 168)
                if all(p % j for j in range(2, int(p**0.5)+1)) and roots(p)}
    expected = {(b, c, r, s) for b in eligible for c in eligible if b < c
                for r in eligible[b] for s in eligible[c]}
    assert len(data) == len(expected) == 196
    assert {tuple(map(int, row[1:5])) for row in data} == expected
    groups = defaultdict(list)
    scores = [[], []]
    checks = [0]*4
    for row in data:
        b, c, r, s, rank = map(int, row[1:6])
        t, logs, hits = row[6:9] if bound == 3 else row[9:12]
        assert rank in (2, 4)
        a = int(rank == 4)
        checks[a] += int(t)
        checks[2+a] += int(hits)
        weight = 1.
        for p in (b, c):
            weight *= (p-1)/(p-2*len(eligible[p]))
        mu = BASE[n]*weight*float(logs)
        scores[a].append([1, 1/(b*c), weight/(b*c), int(t), weight*int(t),
                          float(logs), weight*float(logs), int(hits)])
        groups[b, c].append((a, mu, int(hits)))
    assert tuple(checks) == ARCHIVE[n, bound]
    shares = [fsum(v[i] for v in scores[1])/fsum(v[i] for v in scores[0]+scores[1])
              for i in range(8)]
    print("C14.147 shares", *(f"{v:.8f}" for v in shares))
    assert abs(shares[0]-136/196) < 1e-12
    assert abs(shares[1]-0.672958) < 5e-7 and abs(shares[2]-0.662114) < 5e-7
    assert abs(shares[6]-shares[4]) < 0.00017
    def sums(g):
        return (fsum(m for a,m,y in g), fsum(a*m for a,m,y in g),
                sum(y for a,m,y in g), sum(a*y for a,m,y in g))
    allrows = sum(groups.values(), [])
    M, M4, Y, Y4 = sums(allrows)
    p = M4/M
    rate = Y/M
    B = W = VB = VW = RB = RW = 0.
    print(f"n={n} M={bound} billion  b c roots full expected hits B W")
    for (b,c), g in groups.items():
        m, m4, y, y4 = sums(g)
        q = m4/m
        between = (q-p)*(y-rate*m)
        within = y4-q*y
        B += between
        W += within
        VB += m*(y/m-rate)**2
        VW += fsum(z*(h/z-y/m)**2 for _,z,h in g)
        RB += m*(q-p)**2
        RW += m*q*(1-q)
        print(b,c,len(g),sum(a for a,_,_ in g),*(f"{v:.5f}" for v in [m,y,between,within]))
    assert isclose(B+W, Y4-p*Y, abs_tol=1e-10)
    assert isclose(RB+RW, M*p*(1-p))
    assert isclose(VB+VW, fsum(m*(y/m-rate)**2 for a,m,y in allrows))
    assert B*B <= VB*RB+1e-9 and W*W <= VW*RW+1e-9
    print("predicted, observed, raw error, full predicted, full hits, full error")
    print(M,Y,Y-M,M4,Y4,Y4-M4)
    print("share, hits share, B, W, B/Y, W/Y, aggregate full component")
    print(p,Y4/Y,B,W,B/Y,W/Y,p*(Y-M))
    print("error energies, rank energies, projected fractions")
    print(VB,VW,RB,RW,B*B/(VB*RB),W*W/(VW*RW))


if __name__ == "__main__":
    with Path(__file__).with_name("roots.csv").open() as file:
        rows = list(reader(file))
    assert len(rows) == 392
    for n, bound in ARCHIVE:
        report(n,bound,[r for r in rows if int(r[0]) == n])
