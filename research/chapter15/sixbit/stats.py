from collections import Counter
from itertools import combinations
M=[list(map(int,r.strip())) for r in open('matrix.txt')]
near={60,61,64,68,74,76,89,106,118}
sol=[set(map(int,l.split())) for l in open('solutions.txt')]
print(len(sol),Counter(len(S-near) for S in sol))
print('pivot',Counter(len(S&{120,119,116,109,94,63}) for S in sol))
print('pair',Counter(tuple(sorted(S&{60,61,63})) for S in sol))
for S in sol:
 a,b=sorted(S&{60,61,63})
 T=sorted(S-{a,b})
 assert all(d>63 for d in T)
 V=[tuple(r[d] for d in T)+(r[a]^r[b],) for r in M[::2]]
 print(len(set(v[:-1] for v in V)),min(sum(a!=b for a,b in zip(u,v)) for u,v in combinations(V,2)))
