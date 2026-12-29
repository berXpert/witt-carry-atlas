"""RR4. Plane sums on all functions and on functions of depth alone."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from math import comb,prod
from budget import bounds,histories,lines,third

if not __debug__:
    raise RuntimeError("enable assertions")


# Store the two nonzero level sets as disjoint bit masks.
def masks(values):
    a = b = 0
    for i,v in enumerate(values):
        if v%3==1:
            a |= 1<<i
        if v%3==2:
            b |= 1<<i
    return a,b


count_bits = getattr(int,"bit_count",lambda n: bin(n).count("1"))


def dot(row,col):
    a,b = row
    c,d = col
    return (count_bits((a&c)|(b&d))-count_bits((a&d)|(b&c)))%3


def insert(basis,row):
    a,b = row
    while a|b:
        pivot = (a|b)&-(a|b)
        if pivot not in basis:
            basis[pivot] = (a,b) if a&pivot else (b,a)
            return True
        c,d = basis[pivot]
        if b&pivot:
            c,d = d,c
        # Subtract the signed pivot row.
        zero = ~(a|b)
        blank = ~(c|d)
        a,b = (a&blank)|(zero&d)|(b&c),(b&blank)|(zero&c)|(a&d)
    return False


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


def structures(Y):
    groups = lines(Y)
    hits = defaultdict(int)
    count = 0
    anchors = []
    index = {p:1<<i for i,p in enumerate(Y)}
    for family in groups.values():
        mask = {L:sum(index[p] for p in L) for L in family}
        lookup = {x:L for L in family for x in L}
        partial = defaultdict(list)
        for a,b in combinations(family,2):
            c = lookup.get(third(a[0],b[0]))
            if c:
                if b<c:
                    hits[mask[a]|mask[b]|mask[c]] += 1
            else:
                key = min(third(a[0],p) for p in b)
                partial[key].append(mask[a]|mask[b])
        for copies in partial.values():
            count += comb(len(copies),2)
            for other in copies[1:]:
                assert not copies[0]&other
                anchors.append((copies[0],other))
    assert all(v==4 for v in hits.values())
    estimate = bounds(groups,len(Y),len(Y[0])//2)
    assert len(hits)*12<=estimate[5] and count<=estimate[6]
    return [(m,0) for m in sorted(hits)],anchors,count


def components(Y,fibers):
    groups = []
    for p in Y:
        merged = set(fibers[p])
        for old in groups[:]:
            if old & merged:
                merged |= old
                groups.remove(old)
        groups.append(merged)
    groups = sorted(sorted(g) for g in groups)
    columns = [masks(bool(set(g)&fibers[p]) for p in Y) for g in groups]
    assert sum(count_bits(a) for a,b in columns)==len(Y)
    return groups,columns


def restriction(rows,columns):
    basis = {}
    for row in rows:
        insert(basis,masks(dot(row,v) for v in columns))
    return basis


def trits(row,n):
    a,b = row
    return ''.join(str(((a>>i)&1)+2*((b>>i)&1)) for i in range(n))


def check(x,s,k,words):
    fibers = defaultdict(set)
    for w,p,h in words:
        fibers[p[:2*k]].add(h)
    Y = sorted(fibers)
    n = len(Y)
    mixed = sum(len(h)>1 for h in fibers.values())
    groups,columns = components(Y,fibers)
    cubic = {}
    for d in range(4):
        for m in combinations_with_replacement(range(2*k),d):
            insert(cubic,masks(prod(p[i] for i in m) for p in Y))
    dual = list(kernel(cubic,n))
    assert not any(dot(w,v) for w in dual for v in cubic.values())
    depth = restriction(dual,columns)
    planes,anchors,count = structures(Y)
    plain = {}
    pids = [i for i,row in enumerate(planes) if insert(plain,row)]
    extended = dict(plain)
    aids = [i for i,row in enumerate(anchors) if insert(extended,row)]
    assert not any(dot(row,v) for row in extended.values() for v in cubic.values())
    plain_d = restriction(plain.values(),columns)
    extended_d = restriction(extended.values(),columns)
    # All three depth restrictions have a simple exact row space.
    # Probe differences among consecutive noninitial classes, then compare ranks.
    assert groups[0]==[10206]
    for span,last in [(plain_d,3 if x==s and k>=4 else len(groups)-1),
                      (extended_d,3 if x==s and k>=4 else len(groups)-1),
                      (depth,4 if x==s and k>=5 else len(groups)-1)]:
        assert len(span)==last-1
        for i in range(1,last):
            assert not insert(span.copy(),(1<<i,1<<(i+1)))
    print(f'x={x} s={s} k={k} N={n} mixed={mixed} cubic={len(cubic)} '
          f'planes={len(planes)} pairs={count} anchors={len(anchors)} '
          f'all={len(plain)}/{len(extended)}/{len(dual)} '
          f'depth={len(plain_d)}/{len(extended_d)}/{len(depth)}')
    print('depth groups',groups)
    print('basis planes',*pids,'anchors',*aids)
    for label,span,dspan in [('planes',plain,plain_d),('augmented',extended,extended_d)]:
        if len(span)<len(dual):
            w = next(r for r in dual if insert(span.copy(),r))
            f = next(g for g in kernel(span,n) if dot(w,g))
            assert all(not dot(f,v) for v in span.values())
            print(label,'all',trits(w,n),trits(f,n),dot(w,f))
        if len(dspan)<len(depth):
            assert x==s and k>=4
            for h in ([10926,10962] if k==4 else [10926]):
                f = columns[groups.index([h])]
                assert all(not dot(f,v) for v in span.values())
                w = next(r for r in dual if dot(r,f))
                print(label,'depth',trits(w,n),h,dot(w,f))


sectors = histories()
silent = {w for rows in sectors.values() for w,p,h in rows if h is None}
assert silent=={'2122221212111','2122222212111','1211111121222','1211112121222'}
for (x,s),rows in sorted(sectors.items()):
    # Full graph depth for these four histories from the RR4 ghost check.
    words = [(w,p,10962 if h is None else h) for w,p,h in rows]
    for k in range(1,7):
        check(x,s,k,words)
