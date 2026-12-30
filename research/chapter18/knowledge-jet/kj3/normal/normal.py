"""Canonical quotient keys after normalizing projected E to its head."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
import sys
sys.path.insert(0, '../../../contact40')
from sweep import step, flip

change = lru_cache(maxsize=100000)(step)


def weight(j):
    b, d = 1, 324+j
    while d%3 == 0:
        b *= 3
        d //= 3
    return b


def canonical(k, E, T):
    d = 648+k
    shifts = [(j,weight(j)) for j,v in enumerate(T) if v]
    paths = {(E,T),(flip(E,d),flip(T,324))}
    for i in range(1,len(E)+1):
        m = min(len(T),min(j+i*b for j,b in shifts))
        best = min((G[0],S[:m]) for G,S in paths)
        if m == len(T):
            return best
        assert i < len(E)
        paths = {(change(G,d,i,c),change(S,324,i,c,False))
                 for G,S in paths if (G[0],S[:m]) == best
                 for c in ([-G[i]*d*G[0]%3] if (d+i)%3 else range(3))}
    raise AssertionError("insufficient E prefix")


def compress(table):
    # Positions common to every row can never distinguish unlike labels.
    positions = [j for j in range(len(next(iter(table))))
                 if len({row[j] for row in table}) > 1]
    differences = {frozenset(j for j in positions if a[j]!=b[j])
                   for a in table for b in table if table[a]<table[b]}
    for size in range(len(positions)+1):
        for indices in combinations(positions,size):
            if all(d.intersection(indices) for d in differences):
                return indices
    raise AssertionError("conflicting labels")


def main(data):
    rows = defaultdict(set)
    counts = Counter()
    while info := data.read(4):
        x,s,t,k = info
        assert k in (190,191) and x+s == 3
        E = data.read(30)
        T = data.read(324-k)
        assert len(T)==324-k and E[0] and T[0]
        counts[k,t] += 1
        # KJ2 detects t=1 separately by J at offset 72.
        if t!=1:
            rows[k,x,s].add((E,T[:127 if k==190 else 129],t))
    assert sum(counts.values()) == 34554
    print('parents (k,trit)',sorted(counts.items()))
    for (k,x,s),group in sorted(rows.items()):
        table = {}
        heads = set()
        for E,T,t in sorted(group):
            c,S = canonical(k,E,T)
            heads.add(c)
            assert table.setdefault(S,t)==t
        assert len(heads)==1
        indices = compress(table)
        assert len(indices)==6
        print('k x s',k,x,s,'records',len(group),'quotients',len(table),'offsets',*indices)
        for t in (0,2):
            keys = {''.join(str(S[i]) for i in indices) for S in table if table[S]==t}
            print('trit',t,'codes',len(keys),*sorted(keys))


if __name__=='__main__':
    with open(sys.argv[1],'rb') as data:
        main(data)
