#!/usr/bin/env python3
"""Finite replay of the December 30 scout; see companion report."""
import sys
from itertools import combinations, product
from hashlib import sha256

sys.path.insert(0, "research/chapter15/erasure")
from coefficients import responses

W = list(product(range(3), repeat=5))
T, U = responses(3, 5), responses(3, 6)
R = [T[w] for w in W]
def order(r):
    return next(i for i, x in enumerate(r) if x)
F = [order(U[w+(1,)]) != order(U[w+(2,)]) for w in W]
assert sha256(b"".join(R)).hexdigest() == "4c144dc01cc4fd6a26afd72ac951f06d1f897c24678d95b5f9a64e143f2c49a4"
assert sha256(bytes(F)).hexdigest() == "ff4dcc4b529cd0b3675045c68c9845a1cd87fb75a08eeb79bfba0ac9a56ccf4e"
P = [(i,j) for i,j in combinations(range(243),2) if F[i]!=F[j]]
S = [(i,j) for i,j in P if i//3==j//3]
X = [(i,j) for i,j in P if i//3!=j//3]
pivot = {484,644,696,712,716}
const = {d for d in range(729) if len({r[d] for r in R}) == 1}
assert const == {0,485,647,701,*range(717,729)}
L = [d for d in range(1,485) if d not in pivot|const]
H = [d for d in range(485,717) if d not in pivot|const]
def active(d):
    return any(len({R[i+b][d] for b in range(3)}) > 1 for i in range(0,243,3))
A = [d for d in L if active(d)]
I = [d for d in L if not active(d)]
assert all(not active(d) for d in H)
assert I == [467,476,477,478] and len(A) == 479 and len(H) == 225
assert len(P) == 13502 and len(S) == 86
def hits(d, pairs):
    return sum(1 << k for k,(i,j) in enumerate(pairs) if R[i][d] != R[j][d])
M = [hits(d,S) for d in A]
whole = (1 << len(S)) - 1
Aall = [d for d,m in zip(A,M) if m == whole]
assert Aall == [472,473,475,479,480,481,482,483]
assert all(all(len({R[i+b][d] for b in range(3)})==3 for i in range(0,243,3)) for d in Aall)
weight = [sum(F[i:i+3]) for i in range(0,243,3)]
bad_2 = 0
for h in H:
    G = {}
    for u in range(81):
        key = tuple(R[3*u][d] for d in I+[h])
        G.setdefault(key,set()).add(weight[u])
    bad_2 += any(len(v)>1 for v in G.values())
assert bad_2 == len(H)
def dist(i,j,D):
    return sum(R[i][d]!=R[j][d] for d in D)
Hfull = (1 << len(H)) - 1
hm = {(i,j): sum(1 << k for k,d in enumerate(H) if R[3*i][d] != R[3*j][d]) for i,j in combinations(range(81),2)}
def constraints(D):
    tmp = [(dist(i,j,D),i,j,hm[i//3,j//3]) for i,j in X]
    return sorted(x for x in tmp if x[0]<2)
C0 = constraints(I)
C1 = [constraints(D) for D in combinations(I,3)]
def high_finish(T,C):
    feasible = Hfull
    for d,i,j,m in C:
        s = d + dist(i,j,T)
        if s == 0:
            return 0
        if s == 1:
            feasible &= m
            if not feasible:
                return 0
    return feasible
n = low_ok = 0
high_ok = [0]*len(C1)
for i,j in combinations(range(len(A)),2):
    if (M[i]|M[j]) != whole:
        continue
    need = whole ^ (M[i]&M[j])
    for k in range(j+1,len(A)):
        if (M[k]&need) != need:
            continue
        n += 1
        Q = (A[i],A[j],A[k])
        low_ok += all(d+dist(x,y,Q)>=2 for d,x,y,_ in C0)
        for a,C in enumerate(C1):
            high_ok[a] += high_finish(Q,C).bit_count()
assert (n,low_ok,high_ok) == (17182,0,[0]*4)
positive = [716,712,696,644,484,473,638,688]
assert min(dist(i,j,positive) for i,j in combinations(range(243),2)) == 2
for k in range(8):
    D = positive[:k] + positive[k+1:]
    assert min(dist(i,j,D) for i,j in P) == 1
print("Three-active exclusion:", n, low_ok, high_ok, "candidate sets", n*(1+4*len(H)))
