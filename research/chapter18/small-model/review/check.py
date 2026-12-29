"""Seven units by sign normalization and the sparse triangular update."""
from collections import Counter, defaultdict
from itertools import product

if not __debug__:
    raise RuntimeError("enable assertions")


def read(first, second):
    # Normalize x to 1. Keep signed integers until the last step.
    A, B = [1], [-1]
    for a, b in zip(first, second):
        z = B[0]-a
        tail = [v+a*u for u,v in zip(A[1:],B[1:])]
        A.append(0)
        for i in range(len(A)-1,1,-1):
            A[i] += a*A[i-1]+b*z*tail[i-2]
        A[1] += a-b*z*z
        B = [z]+tail+[0]
    s = B[0]%3
    if not s:
        return None
    F = [0]+[s*v+u for u,v in zip(A[1:],B[1:])]+[0]
    depth = next(h for i,h in enumerate((378,396,402,404))
                 if (s*A[i]+s*F[i]+F[i+1])%3)
    return s, tuple(t%3 for pair in zip(A[1:],B[1:]) for t in pair), depth


def first_slots(a,b):
    i,j,k = b
    return {(1,1,-1):(1-i-k,-1), (1,-1,1):(1-i-j-k,-1-j),
            (-1,1,1):(1-j-k,-1-j), (1,1,1):(-i-k,i),
            (-1,-1,-1):(-j-k,j)}[a]


rows = defaultdict(list)
triples = list(product((1,-1),repeat=3))
for a,b in product(triples,repeat=2):
    record = read(a,b)
    if record is None:
        continue
    s,p,h = record
    u,v,r,t = p[:4]
    assert (u,v) == tuple(z%3 for z in first_slots(a,b))
    if s==1:
        expected = 378 if (u+v+1)%3 else (396 if u else 402)
    else:
        expected = 378 if (u,v)!=(0,2) else (396 if r else 402)
        if (u,v)==(0,2):
            assert (r,t) == ((0,2) if a[0]==1 else (2,0))
    assert h == expected
    rows[s].append((p,h))

for s in (1,2):
    assert len(rows[s]) == (24 if s==1 else 16)
    for n in (2,4,6):
        labels = defaultdict(set)
        for p,h in rows[s]:
            labels[p[:n]].add(h)
        counts = Counter(tuple(sorted(H)) for H in labels.values())
        print(s,n,len(labels),sorted(counts.items()))
