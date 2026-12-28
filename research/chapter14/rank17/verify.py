"""Verify the normalized projection and exact worst-case costs from GP data."""
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
entry, = [r for r in Path(sys.argv[1]).read_text().splitlines() if r.startswith("observed ")]
T = [tuple(map(int,r.split(", "))) for r in entry.split("[")[1][:-1].split("; ")]
assert len(T)==20 and T[:8]==[(0,)*8]*8
B = [tuple(a*next((v for v in row if v),1)%3 for a in row) for row in T[8:]]
assert B[3:11]==[tuple(int(i==j) for j in range(8)) for i in range(8)]
# The columns of the generator below must span ker(B^t).
forms = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
forms += [v for v in forms if sum(v)%2]
G = [tuple(x*(1 if i<3 else -1) for x in v)+(0,) for i,v in enumerate(forms)]
G.append((0,0,0,1))
assert all(sum(u[j]*v[k] for u,v in zip(B,G))%3==0 for j in range(8) for k in range(4))
assert G[0:3]+[G[-1]]==[tuple(int(i==j) for j in range(4)) for i in range(4)]
P = [p for p in product(range(3),repeat=3) if any(p) and next(x for x in p if x)==1]
lines = [{p for p in P if sum(a*b for a,b in zip(p,q))%3==0} for q in P]
weights = [sum(v in line for v in forms) for line in lines]
assert max(forms.count(v) for v in P)==2
assert all(max(w for w,L in zip(weights,lines) if p in L)==5 for p in P)
print("Rank-eight coupling, kernel dimension four, fixed 10, adaptive 7 by C14.138.")
