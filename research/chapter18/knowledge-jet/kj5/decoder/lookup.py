"""Normalize a tangent orbit, then minimize a shared coordinate mask."""
import sys
from collections import defaultdict
from itertools import product
sys.path[:0] = ['../../../contact38','../../kj3/normal']
from abstract import law
from normal import change, weight


def canonical(k, E, T):
    """Minimize the stripped quotient after zeroing the retained E tail."""
    d = 648+k
    shifts = [(j,weight(j)) for j,v in enumerate(T) if v]
    paths = {(E,T)}
    for i in range(1,len(T)+1):
        m = min(len(T),min(j+i*b for j,b in shifts))
        best = min(S[:m] for G,S in paths)
        if m == len(T):
            return best
        nex = set()
        for G,S in paths:
            if S[:m] != best:
                continue
            forced = i < len(G) and (d+i)%3
            for c in ([-G[i]*d*G[0]%3] if forced else range(3)):
                nex.add((change(G,d,i,c),change(S,324,i,c,False)))
        paths = nex
    raise AssertionError("unstable quotient")


def read(data):
    answers = []
    for b,a,c,p,q in product((1,2),repeat=5):
        s = (b-a-p)%3
        if s:
            answers.append((3-b,s,tuple(law(b,a,c,p,q,3-s,j) for j in (1,2))))
    assert len(answers)==24
    groups = defaultdict(set)
    for _ in range(320*32):
        for x,s,pair in answers:
            X,S,k = data.read(3)
            assert (x,s)==(X,S)
            if k==197:
                groups[x,s,k,0].add((b'',b'',pair))
            else:
                E,T = data.read(6),data.read(min(123,311-k))
                assert E[0] and T[0] and len(T)==min(123,311-k)
                groups[x,s,k,E[0]].add((E,T,pair))
    assert not data.read()
    return groups


def lookup(groups, length, width):
    tables = {}
    differences = set()
    for key,rows in sorted(groups.items()):
        labels = {answer for E,T,answer in rows}
        if len(labels)==1:
            tables[key] = {b'': labels.pop()}
            continue
        table = {}
        for E,T,pair in sorted({(E[:length],T[:width],p) for E,T,p in rows}):
            S = canonical(key[2],E,T)
            assert table.setdefault(S,pair)==pair
        for a,b in product(table,repeat=2):
            if table[a]<table[b]:
                differences.add(frozenset(i for i,v in enumerate(a) if v!=b[i]))
        tables[key] = table

    # Inclusion-minimal differences happen to be disjoint for these two tests.
    basis = sorted(sorted(d) for d in differences if not any(e<d for e in differences))
    mask = sorted(d[0] for d in basis)
    assert sum(map(len,basis))==len(set().union(*basis))
    print('E,T',length,width,'minimal differences',basis)
    print('shared offsets',*mask)
    print('x s k head | depth,trit pairs | codes')
    for key,table in tables.items():
        codes = {}
        for S,pair in table.items():
            code = ''.join(str(S[i]) for i in mask if i<len(S)) or '-'
            assert codes.setdefault(code,pair)==pair
        for pair in sorted(set(codes.values())):
            print(*key,'|',*pair,'|',*sorted(c for c in codes if codes[c]==pair))


if __name__=='__main__':
    with open(sys.argv[1],'rb') as data:
        groups = read(data)
    for length,width in [(6,120),(4,123)]:
        lookup(groups,length,width)
