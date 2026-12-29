"""Independent RR10 review using restrictions of a global cubic basis."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

ROOT = Path(__file__).resolve().parents[2]
DEPTHS = (32805,32808,32814,32832,32856)


def pack(values):
    p = n = 0
    for i,v in enumerate(values):
        if v%3==1:
            p |= 1<<i
        if v%3==2:
            n |= 1<<i
    return p,n


def add(a,b):
    p,n = a
    q,m = b
    empty = ~(p|n)
    blank = ~(q|m)
    return (p&blank)|(empty&q)|(n&m), (n&blank)|(empty&m)|(p&q)


def mul(a,b):
    p,n = a
    q,m = b
    return (p&q)|(n&m),(p&m)|(n&q)


def shift(a,offset):
    return a[0]<<offset,a[1]<<offset


def insert(B,a):
    p,n = a
    while p|n:
        bit = (p|n)&-(p|n)
        if bit not in B:
            B[bit] = (p,n) if bit&p else (n,p)
            return True
        p,n = add((p,n),B[bit][::-1] if p&bit else B[bit])
    return False


def rank(rows):
    B = {}
    for row in rows:
        insert(B,row)
    return len(B)


def cubic_basis(points):
    columns = list(map(pack,zip(*points)))
    B = {}
    for d in range(4):
        for t in combinations_with_replacement(range(30),d):
            row = (1<<len(points))-1,0
            for j in t:
                row = mul(row,columns[j])
            if insert(B,row):
                yield t


def block(p):
    return p[0],p[15],p[1],p[3],(p[5]-p[22])%3 if p[1] else 0


def small_planes(points):
    lookup = set(points)
    families = set()
    for a in points:
        lines = []
        for b in points:
            c = tuple((-u-v)%3 for u,v in zip(a,b))
            if a<b<c and c in lookup:
                lines.append((a,b,c))
        for r,s in combinations(lines,2):
            plane = frozenset(tuple((u+v-w)%3 for u,v,w in zip(x,y,a))
                              for x in r for y in s)
            if len(plane)==9 and plane<=lookup:
                families.add(plane)
    return families


image = {}
blocks = defaultdict(list)
for line in (ROOT/'rr8/image/rows.txt').read_text().splitlines():
    key,h,c,_ = line.split()
    p = tuple(map(int,key))
    assert p not in image and len(p)==30
    assert bool(p[1])==(int(h)==32808)
    image[p] = tuple(int(int(h)==d) for d in DEPTHS)+(int(c),)
    blocks[block(p)].append(p)
assert len(image)==26376 and len(blocks)==10
flat = sorted(b for b in blocks if b[2])
small = sorted(set(blocks)-set(flat))
sectors = sorted({b[:2] for b in blocks})
residual = [p for b in small for p in blocks[b]]
index = {p:i for i,p in enumerate(residual)}
assert len(flat)==4 and len(residual)==132

# Use opposite Newton nodes to the construction. Verify that every large
# block is an affine graph over its last eight coordinates.
nodes = residual.copy()
for b in flat:
    grid = {p[22:]:p for p in blocks[b]}
    assert len(blocks[b])==len(grid)==3**8
    base = grid[(0,)*8]
    unit = [grid[tuple(int(i==j) for j in range(8))] for i in range(8)]
    for t,p in grid.items():
        assert all((p[j]-base[j]-sum(t[i]*(unit[i][j]-base[j]) for i in range(8)))%3==0
                   for j in range(22))
        if sum(t)>=13:
            nodes.append(p)
assert len(nodes)==760
basis = list(cubic_basis(nodes))
assert len(basis)==327
print('Newton nodes',len(nodes),'cubic rank',len(basis))


def moment(p):
    return pack(prod(p[i] for i in t) for t in basis)


def projected(p,v):
    b = block(p)
    # Keeping residual weights distinguishes local obstructions in small blocks.
    if p in index:
        return 1<<index[p],0
    return shift(v,len(index)+len(basis)*flat.index(b))


P = {}
for b in small:
    for plane in small_planes(blocks[b]):
        assert all(sum(image[p][j] for p in plane)%3==0 for j in range(6))
        insert(P,(sum(1<<index[p] for p in plane),0))
assert len(P)==18
moments = {p:moment(p) for p in nodes}
local_rank = sum(rank(moments[p] for p in nodes if block(p)==b) for b in blocks)
sector_rank = sum(rank(moments[p] for p in nodes if block(p)[:2]==s) for s in sectors)
ranks = (len(nodes)-len(P),local_rank,sector_rank,len(basis))
assert ranks==(742,732,508,327)
print('ranks after planes, blocks, sectors, pooling',*ranks)


def read(line):
    row = {}
    for token in line.split():
        key,w = token.split(':')
        p = tuple(map(int,key))
        assert p in image and p not in row and w in ('1','2')
        row[p] = int(w)
    return row


def joined(local,keys):
    out = (0,0)
    for i,b in enumerate(keys):
        out = add(out,shift(local[b],len(basis)*i))
    return out


def certify(row):
    projected_row = (0,0)
    local = defaultdict(lambda:(0,0))
    sector = defaultdict(lambda:(0,0))
    total = (0,0)
    for p,w in row.items():
        if p not in moments:
            moments[p] = moment(p)
        b = block(p)
        vec = moments[p]
        v = projected(p,vec)
        if w==2:
            v,vec = v[::-1],vec[::-1]
        projected_row = add(projected_row,v)
        local[b] = add(local[b],vec)
        sector[b[:2]] = add(sector[b[:2]],vec)
        total = add(total,vec)
    assert total==(0,0)
    assert insert(P,projected_row)
    pairing = tuple(sum(w*image[p][i] for p,w in row.items())%3 for i in range(6))
    return joined(local,sorted(blocks)),joined(sector,sectors),pairing


rows = list(map(read,Path(sys.argv[1]).read_text().splitlines()))
assert len(rows)==415
block_rows,sector_rows,outputs = [],[],[]
for i,row in enumerate(rows,1):
    if i<=10:
        assert len({block(p) for p in row})==1
    elif i<=234:
        assert len({block(p)[:2] for p in row})==1
    if 235<=i<=382:
        assert all(p not in index for p in row)
    if 383<=i<=407:
        assert all(p in index for p in row)
    v,w,y = certify(row)
    block_rows.append(v)
    sector_rows.append(w)
    outputs.append(y)
    if i in (10,234,382,407,415):
        r = (len(P)-18,rank(block_rows),rank(sector_rows),rank(map(pack,outputs)))
        print('prefix',i,'independent, block, sector, targets',*r)
        assert r==(i,i-10,max(0,i-234),2 if i>=407 else 0)
assert len(P)==433
assert rank(map(pack,outputs[382:384]))==2
print('target pairings rows 383,384',outputs[382:384])
for i,j in [(1,10),(11,234),(235,382),(383,407),(408,415)]:
    print('support',i,j,sorted(Counter(map(len,rows[i-1:j])).items()))


def hull(points):
    out = set(points)
    while len(out)<=9:
        old = len(out)
        out.update(tuple((-x-y)%3 for x,y in zip(a,b)) for a,b in combinations(sorted(out),2))
        if len(out)==old:
            return out
    raise AssertionError('expected plane')


absent = Counter()
for row in rows:
    if len(row)==12:
        a,b = (hull(p for p,v in row.items() if v==w) for w in (1,2))
        assert len(a)==len(b)==9 and len(a&b)==3 and a^b==set(row)
        missing = len((a&b)-image.keys())
        assert missing
        absent[missing] += 1
print('unobserved points on the common line',sorted(absent.items()))
