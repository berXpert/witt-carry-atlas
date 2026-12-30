"""Tangent normalization on the one head where cut 299 loses the J test."""
from collections import Counter, defaultdict
from functools import lru_cache
import sys

sys.path[:0] = ['../../../contact40', '../../kj3/normal']
from sweep import bound, step
from normal import compress

change = lru_cache(maxsize=50000)(step)


def canonical(H,R):
    shifts = [(j,bound(j)) for j,v in enumerate(R) if v]
    paths = {(H,R)}
    for i in range(1,len(H)+1):
        m = min(len(R),min(j+i*b for j,b in shifts))
        best = min(Y[:m] for X,Y in paths)
        if m == len(R):
            return best
        assert i < len(H)
        paths = {(change(X,2459,i,c),change(Y,1620,i,c,False))
                 for X,Y in paths if Y[:m]==best
                 for c in ([-X[i]*2459*X[0]%3] if (2459+i)%3 else range(3))}
    raise AssertionError("insufficient H prefix")


def read(data):
    groups = defaultdict(set)
    counts = Counter()
    for _ in range(245760):
        x,s,k,h,t = data.read(5)
        k += 100
        if k not in (152,155,188,190,191,196):
            continue
        H,R = data.read(30),data.read(324-k)
        assert len(R)==324-k
        if k!=191:
            continue
        counts[t] += 1
        assert x+s==3 and h==H[0] and R[0]
        if t!=1:  # offset 72 of J separates t=1 before this step
            P = bytes(v if (k+i)%3 else 0 for i,v in enumerate(H))
            groups[x,s,h].add((P,R[:120],t))
    assert not data.read() and counts=={0:6398,1:6398,2:6398}
    print('H[2268] counts',sorted(counts.items()))
    return groups


with open(sys.argv[1],'rb') as data:
    groups = read(data)
for key,rows in sorted(groups.items()):
    table = {}
    for H,R,t in sorted(rows):
        S = canonical(H,R)
        assert table.setdefault(S,t)==t
    indices = compress(table)
    print('x s H-head',*key,'records',len(rows),'normal forms',len(table),'offsets',*indices)
    for t in (0,2):
        codes = {''.join(str(S[i]) for i in indices) for S in table if table[S]==t}
        print('trit',t,'codes',len(codes),*sorted(codes))
