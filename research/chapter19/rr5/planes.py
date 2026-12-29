"""RR5 cubic obstructions restricted to readable functions of raw depth."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from math import prod
from pathlib import Path
from runpy import run_path
import sys
from budget import lines, third, base

if not __debug__:
    raise RuntimeError('enable assertions')
insert = run_path(str(base/'rr3/moments.py'))['insert']


def mask(values):
    a = b = 0
    for i,t in enumerate(values):
        if t%3==1:
            a |= 1<<i
        if t%3==2:
            b |= 1<<i
    return a,b


count_bits = getattr(int,"bit_count",lambda n: bin(n).count("1"))

def dot(u,v):
    a,b = u
    c,d = v
    return (count_bits((a&c)|(b&d))-count_bits((a&d)|(b&c)))%3


def kernel(basis,n):
    pivots = sorted(basis,reverse=True)
    for i in range(n):
        if 1<<i in basis:
            continue
        a,b = 1<<i,0
        for pivot in pivots:
            r = dot((a,b),basis[pivot])
            if r==1:
                b |= pivot
            if r==2:
                a |= pivot
        yield a,b


def trits(row,n):
    a,b = row
    return ''.join(str(((a>>i)&1)+2*((b>>i)&1)) for i in range(n))


def partition(fibers):
    blocks = []
    for values in fibers.values():
        merged = set(values)
        for group in blocks.copy():
            if merged & group:
                merged |= group
                blocks.remove(group)
        blocks.append(merged)
    return sorted(map(sorted,blocks))


def tests(Y,cols,rank):
    plain,extra = {},{}
    if not rank:
        return plain,extra
    idx = {p:1<<i for i,p in enumerate(Y)}
    for family in lines(Y).values():
        lookup = {p:L for L in family for p in L}
        bits = {L:sum(idx[p] for p in L) for L in family}
        anchors = {}
        for a,b in combinations(family,2):
            c = lookup.get(third(a[0],b[0]))
            pair = bits[a]|bits[b]
            if c:
                if b<c:
                    row = (pair|bits[c],0)
                    insert(plain,mask(dot(row,v) for v in cols))
                    if len(plain)==rank:
                        return plain,plain
            else:
                key = min(third(a[0],p) for p in b)
                if key not in anchors:
                    anchors[key] = pair
                else:
                    assert not pair&anchors[key]
                    row = (pair,anchors[key])
                    insert(extra,mask(dot(row,v) for v in cols))
    for v in plain.values():
        insert(extra,v)
    return plain,extra


def analyze(s,k,rows):
    fibers = defaultdict(set)
    for p,h in rows:
        fibers[p[:2*k]].add(h)
    Y = sorted(fibers)
    groups = partition(fibers)
    cols = [mask(bool(set(g)&fibers[p]) for p in Y) for g in groups]
    assert sum(count_bits(a) for a,b in cols)==len(Y)
    cubics = {}
    for d in range(4):
        for m in combinations_with_replacement(range(2*k),d):
            insert(cubics,mask(prod(p[i] for i in m) for p in Y))
    dual = {}
    witnesses = []
    for w in kernel(cubics,len(Y)):
        if insert(dual,mask(dot(w,v) for v in cols)):
            witnesses.append(w)
    span = cubics.copy()
    for col in cols:
        insert(span,col)
    assert len(span)-len(cubics)==len(dual)
    plain,extended = tests(Y,cols,len(dual))
    print('s',s,'k',k,'points',len(Y),'cubic',len(cubics),'classes',len(groups),
          'depth ranks',len(plain),len(extended),len(dual))
    print('groups',groups)
    for name,space in [('plain',plain),('augmented',extended),('dual',dual)]:
        assert all(not insert(dual.copy(),v) for v in space.values())
        print(name,*(trits(space[i],len(groups)) for i in sorted(space)))
        if len(space)<len(dual):
            g = next(v for v in kernel(space,len(groups)) if any(dot(v,u) for u in dual.values()))
            f = mask(sum(dot(g,(1<<j,0)) for j,col in enumerate(cols) if col[0]&(1<<i))
                     for i in range(len(Y)))
            w = next(v for v in witnesses if dot(v,f))
            assert all(not dot(g,u) for u in space.values())
            assert all(not dot(w,v) for v in cubics.values())
            print('separator',trits(g,len(groups)),trits(w,len(Y)),dot(w,f))


path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('ghost')/'rows.txt'
sectors = defaultdict(set)
for w,x,s,p,h,t in map(str.split,path.read_text().splitlines()):
    sectors[int(x),int(s)].add((tuple(int(x)*int(c)%3 for c in p),int(h)))
for s in (1,2):
    assert sectors[1,s]==sectors[2,3-s]
    for k in range(1,8):
        analyze(s,k,sectors[1,s])
