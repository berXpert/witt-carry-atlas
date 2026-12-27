"""Apply the discovered suffix to one shortest representative per tie vertex."""
import sys
from collections import Counter
from ties import load, first, power
from check import audit

if not __debug__:
    raise RuntimeError("Enable assertions")
graph, _, paths = audit["load"]()
ties = {w: graph[i][0] for i,w in paths.items()
        if graph[i][1] == 2*graph[i][0] and graph[i][0]%3 == 0}
print("ties", len(ties))
jobs = {}
for w, (a,b) in load(sys.argv[1], {w:2*k for w,k in ties.items()}):
    k = ties[w]
    assert first(a)[0] == k and first(b)[0] == 2*k
    fast = str(3-b[2*k])
    v = w+"0"+fast+str(b[2*k])*2+"0"+fast*2
    assert len(v) <= 28
    jobs[v] = k
counts = Counter()
for v,(a,b) in load(sys.argv[1], {v:41*k for v,k in jobs.items()}):
    k = jobs[v]
    if not a[39*k] or not b[36*k] or any(a[:39*k]) or any(b[:36*k]):
        counts["off pair"] += 1
        continue
    h = 13*k//3
    x = [(q+r)*b[36*k]%3 for q,r in zip(a[36*k:36*k+h+1], b[36*k:36*k+h+1])]
    y = [q*a[39*k]%3 for q in a[39*k:39*k+h//3+1]]
    assert len(x) == h+1 and len(y) == h//3+1
    p,q = power(x,26,3),power(y,8,3)
    diff = [(r-(q[i//3] if i%3 == 0 else 0))%3 for i,r in enumerate(p)]
    if any(diff):
        j,c = first(diff)
        counts["lower" if j < h else "equal"] += 1
        if j == h:
            print("equal", v, k, j, c)
    else:
        counts["higher"] += 1
        print("higher", v, k, flush=True)
print(sorted(counts.items()))
