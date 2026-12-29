"""RR10. Tensor differences and lifted residual relations over F3."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")
here = Path(__file__).resolve().parent
base = here.parent
ops = run_path(str(base/'rr3/moments.py'))
insert,plus,times = (ops[k] for k in ('insert','plus','times'))
units = (1,2)
F = (0,1,2)


def mask(seq):
    a=b=0
    for i,t in enumerate(seq):
        if t%3==1:
            a |= 1<<i
        if t%3==2:
            b |= 1<<i
    return a,b


def digit(v,i):
    return ((v[0]>>i)&1)+2*((v[1]>>i)&1)


def terms(v):
    a,b = v
    bits = a|b
    while bits:
        t = bits & -bits
        yield t.bit_length()-1,1 if t&a else 2
        bits ^= t


def load():
    grid,blocks = {},defaultdict(list)
    for line in (base/'rr8/image/rows.txt').read_text().splitlines():
        raw,h,l,n = line.split()
        p = tuple(map(int,raw))
        if int(h)==32808:
            grid[p[0],(p[5]-p[22])%3,p[22:]] = p
        else:
            blocks[p[0],p[15],p[3]].append(p)
    assert len(grid)==26244 and len(blocks)==6
    return grid,blocks


def patterns(d):
    for idx in combinations_with_replacement(range(8),d):
        q = tuple(idx.count(i) for i in range(8))
        if max(q)<=2:
            yield q


def tensors(grid,x,delta,d):
    # None means take the difference at 2 and 1.
    for q in patterns(d):
        row = {}
        axes = [units if t is None else (t,) for t in (x,delta)]
        for a,b in product(*axes):
            sign = (a if x is None else 1)*(b if delta is None else 1)
            for z in product(*(F[:j+1] for j in q)):
                w = sign*(-1)**sum(j==1 and u==0 for j,u in zip(q,z))
                row[grid[a,b,z]] = w%3
        yield row


def evaluation(P):
    one = ((1<<len(P))-1,0)
    affine = {1:one}
    cols = [mask(col) for col in zip(*P)]
    for col in cols:
        insert(affine,col)
    quad = {}
    for a,b in product(affine.values(),repeat=2):
        insert(quad,times(a,b))
    cubics = {}
    for a,b in product(affine.values(),quad.values()):
        insert(cubics,times(a,b))
    return affine,quad,cubics


def vanishing(P,affine,quad):
    # On the four large spaces p equals its affine reconstruction.
    def errors(p):
        x=p[0]
        q=[x,-x,x,0,0,p[5],x]+[-t for t in p[22:]]+[x,0,x,0,0,0,-x,*p[22:]]
        q[8]+=x
        q[11]-=p[22]
        q[14]-=p[23]+x
        return [(u-v)%3 for u,v in zip(p,q)]
    K = {}
    for col in zip(*(errors(p) for p in P)):
        for v in quad.values():
            insert(K,times(mask(col),v))
    delta = mask((p[5]-p[22])**2-1 for p in P)
    for v in affine.values():
        insert(K,times(delta,v))
    return K


def columns(basis,n):
    return [mask(digit(v,i) for v in basis.values()) for i in range(n)]


def relations(cols,order):
    # Eliminate with the original point weights attached.
    piv = {}
    for i in order:
        v,w = cols[i],(1<<i,0)
        while v[0]|v[1]:
            bits = v[0]|v[1]
            t = bits & -bits
            if t&v[1]:
                v,w = v[::-1],w[::-1]
            if t not in piv:
                piv[t] = v,w
                break
            a,b = piv[t]
            v,w = plus(v,a[::-1]),plus(w,b[::-1])
        else:
            yield w


def targets(P):
    for kind in (0,1):
        row = {}
        for p in P:
            x,s,u,v = p[0],p[15],p[14],p[29]
            if p[3] or p[20]:
                continue
            w = x*s*u*v if not kind else (x*s if v==0 else 0)
            if w%3:
                row[p] = w%3
        assert len(row)==(16,12)[kind]
        yield row


def extension(p,grid):
    x,d,z = p[0],(p[5]-p[22])%3,p[22:]
    if d:
        return [(grid[x,d,z],1)]
    return [(grid[x,a,z],2) for a in units]


def add(a,b,k=1):
    return tuple((x+k*y)%3 for x,y in zip(a,b))


def families(P):
    # Each line appears once, rooted at its least point.
    live = set(P)
    lines = defaultdict(list)
    for a,b in combinations(sorted(P),2):
        d = add(b,a,-1)
        c = add(b,d)
        if c>b and c in live:
            lines[d].append((a,b,c))
    return lines


def squares(lines):
    # Two pairs of parallel lines with equal sums in the quotient by d.
    for d,L in lines.items():
        buckets = defaultdict(list)
        for a,b in combinations(L,2):
            mid = min(add(a[0],p) for p in b)
            for c,f in buckets[mid]:
                yield {p:t for pair,t in [((a,b),1),((c,f),2)] for l in pair for p in l}
            buckets[mid].append((a,b))


def bridges(P):
    # First bridge: three whole lines, x=1, s=-1, y=U18=0.
    yield {p:1 for p in P if p[0]==1 and p[15]==2 and p[11]==0
           and (p[14]+p[29]-2*bool(p[20]))%3==0}

    # Two antipodal bridges. Each tuple specifies a directed segment
    # by (s, w, u+v, v at +1, v at -1), at x=1, U18=0.
    for pattern in [
        [(1,0,1,0,1),(2,0,1,1,0),(2,1,2,2,0),(1,1,0,0,2)],
        [(1,0,1,2,1),(2,0,1,0,2),(1,1,2,0,1),(2,2,2,1,2)]
    ]:
        row = {}
        for s,w,c,a,b in pattern:
            for v,weight in ((a,1),(b,2)):
                p, = (q for q in P if q[0]==1 and q[15]==s and not q[3] and
                       q[20]==w and q[11]==0 and q[29]==v and (q[14]+v)%3==c)
                row[p]=row[tuple(-i%3 for i in p)]=weight
        yield row


def residual(grid,blocks):
    P = [p for B in blocks.values() for p in B]
    span = {}
    for B in blocks.values():
        cols = columns(evaluation(B)[2],len(B))
        for w in relations(cols,range(len(B))):
            weights = {B[i]:v for i,v in terms(w)}
            insert(span,mask(weights.get(p,0) for p in P))
    assert len(span)==28
    affine,quad,cubic = evaluation(P)
    K = vanishing(P,affine,quad)
    assert (len(cubic),len(K))==(79,71)
    lines = families(P)

    def independent(row):
        return insert(span,mask(row.get(p,0) for p in P))

    for row in targets(P):
        assert independent(row)
        yield row
    for row in squares(lines):
        if independent(row):
            yield row
    assert len(span)==53

    def lift(row,constant=False):
        result = row.copy()
        for p,t in row.items():
            ext = [(grid[1,1,p[22:]],1)] if constant else extension(p,grid)
            for g,v in ext:
                result[g]=(result.get(g,0)-t*v)%3
        return {p:t for p,t in result.items() if t}

    def passes(row):
        w = [(i,row[p]) for i,p in enumerate(P) if p in row]
        return all(sum(t*digit(v,i) for i,t in w)%3==0 for v in K.values())

    for L in lines.values():
        for a,b in combinations(L,2):
            for t in units:
                row = {p:1 if p in a else t for p in a+b}
                if passes(row) and len(lift(row))==12 and independent(row):
                    yield lift(row)
    assert len(span)==58
    for j,row in enumerate(bridges(P)):
        assert passes(row) and independent(row)
        yield lift(row,constant=j==0)
    assert len(span)==61


def emit(row):
    print(' '.join(''.join(map(str,p))+':'+str(w) for p,w in sorted(row.items())))


def main():
    grid,blocks = load()
    rows = [row for x in units for row in tensors(grid,x,None,3)]
    rows.extend(tensors(grid,None,1,3))
    rows.extend(tensors(grid,None,None,2))
    assert len(rows)==372
    rows.extend(residual(grid,blocks))
    assert len(rows)==405
    for row in rows:
        emit(row)


if __name__=='__main__':
    main()
