"""Exact finite checks for C14.130 over F3, including the cycle 13 game replay."""
from itertools import combinations_with_replacement
import sys
sys.path.insert(0,'research/chapter14/rank13')
from query import Counter, combinations, product, Path, fixed, value, reduce_rows, kernel, costs

def space(rows,n):
    return reduce_rows(kernel(rows,n))

# A first dimension drop in dimension 4 leaves a plane of projective forms.
points = [p for p in product(range(3),repeat=3) if any(p)
          and next(t for t in p if t)==1]
lines = [{i for i,q in enumerate(points) if sum(a*b for a,b in zip(p,q))%3==0}
         for p in points]
basis = tuple(points.index(v) for v in [(1,0,0),(0,1,0),(0,0,1)])
tested = 0
for r in range(4):
    for extra in combinations_with_replacement(range(13),r):
        N = basis+extra
        M = max(Counter(N).values())
        heavy = [line for line in lines if sum(i in line for i in N)>=M+2]
        assert len(set().union(*heavy))<13
        tested+=1
print('plane tests',tested)
binary = [(1,0,0,0)]+[(0,)+p for p in product(range(2),repeat=3) if any(p)]
H = reduce_rows(zip(*binary))
assert (fixed(H),value(H))==(7,5)
print('size 12',fixed(H),value(H))

# Projective multiplicities of parity-check columns, ignoring zeros.
def signature(x,y):
    counts = Counter((1,a*b%3) if a else (0,1)
                     for a,b in zip(x,y) if a or b)
    return tuple(sorted(counts.values()))

table={}
for ns in combinations_with_replacement(range(9),4):
    if sum(ns)>8 or ns[2]==0:
        continue
    P=[(0,0)]*(8-sum(ns))
    for pair,n in zip([(1,0),(0,1),(1,1),(1,2)],ns):
        P.extend([pair]*n)
    rows=list(zip(*P))
    H=space(rows,8)
    table[signature(*rows)]=(fixed(H),value(H))
assert len(table)==44 and max(f-v for f,v in table.values())==1
print('dimension 6', sorted(Counter(table.values()).items()))

def nine(t):
    # A query in the support leaves a full eight-space.
    if t==9:
        return (8,8)
    x=(1,)*t+(0,)*(8-t)
    worst=max(table[sig][1] for y in product(range(3),repeat=8)
              for sig in [signature(x,y)] if len(sig)>=2)
    return fixed(space([x+(0,)],9)),min(8,1+worst)

nine_table=[nine(t) for t in range(1,10)]
assert max(f-v for f,v in nine_table)<=1
print('dimension 8', nine_table)

for n in (10,11):
    for line in Path(f'research/chapter14/rank{n}/replay.txt').read_text().splitlines():
        if line.startswith(('retained, corrected','rectangular')):
            A = [tuple(map(int,r.split(', '))) for r in line.rsplit('[',1)[1][:-1].split('; ')]
            cols = tuple(zip(*A))
            m = len(A)
            k = max(0,m-7)
            groups = Counter(costs(cols,m,I) for I in combinations(range(m-1),k))
            print('archive',m,k,sorted(groups.items()))
            if m==10:
                print('nine hidden',sorted(Counter(nine_table[sum(bool(x) for x in col)-1] if any(col) else (0,0) for col in cols).items()))
