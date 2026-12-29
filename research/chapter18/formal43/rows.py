"""Generate the certificate block in Reverse43.lean. Run with Python 3."""
from itertools import product

states = [(z,u,v,a) for z,u,v,a in product(range(3),range(3),range(3),(1,2)) if u or v]
edges = []
for z,u,v,a in states:
    out = []
    for p in (1,2):
        w = (z-p) % 3
        e = int(w != 0)
        y = (v+p*u) % 3
        x = ((1+p)*u+e*y) % 3
        if x or y:
            out.append(states.index((w,x,y,p*(1+e)*a % 3)))
    edges.append((out[0],out[-1]))

# Row i contains the exact-length destination masks from i in increasing order.
front = [1 << i for i in range(48)]
rows = front[:]
for n in range(1,18):
    front = [front[u] | front[v] for u,v in edges]
    for i,m in enumerate(front):
        rows[i] |= m << (48*n)

for col, name in enumerate(('left','right')):
    print(f"private def {name} (i : Idx) : Idx :=")
    print("  ([" + ", ".join(str(pair[col]) for pair in edges) + "] : List Idx).getD i.val 0")
print("private def row (i : Idx) : ℕ :=")
print("  ([\n    " + ",\n    ".join(hex(r) for r in rows) + "] : List ℕ).getD i.val 0")
