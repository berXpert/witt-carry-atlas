"""C14.138. Use the observed arithmetic rectangle as the only game input."""
import sys
sys.path.insert(0,'research/chapter14/rank13')
from query import Counter, Path, costs, product

data = Path(sys.argv[1]).read_text().splitlines()
rect, = [r for r in data if r.startswith('observed ')]
A = [tuple(map(int,r.split(', '))) for r in rect.split('[')[1][:-1].split('; ')]
assert len(A)==12 and all(len(r)==4 for r in A)
assert costs(tuple(zip(*A)),12,range(4))==(7,5)
print('Arithmetic rectangle: fixed 7, adaptive 5.')

from itertools import combinations
P = [p for p in product(range(3),repeat=3) if any(p) and next(x for x in p if x)==1]
lines = [{i for i,q in enumerate(P) if sum(a*b for a,b in zip(p,q))%3==0}
         for p in P]
assert len(P)==len(lines)==13
covers=Counter()
for k in range(4,14):
    for family in combinations(lines,k):
        degrees = [sum(i in line for line in family) for i in range(13)]
        if min(degrees)==0 or max(degrees)==4:
            continue
        assert k>=6
        if k==6:
            assert degrees.count(3)<=4
        covers[k]+=1
print("Nonpencil covers",sorted(covers.items()))

for gap in (3,4):
    w=[(2 if gap==4 or sum(p)%2 else 1) if max(p)==1 else 0 for p in P]
    weights=[sum(w[i] for i in L) for L in lines]
    totals=[max(t for t,L in zip(weights,lines) if i in L) for i in range(13)]
    h=sum(w)+1
    assert min(totals)==max(totals)==max(w)+gap
    print("Size, fixed, adaptive",2*h-4,h-max(w),h-min(totals))

for n in range(11,16):
    for k in range(11,n+1):
        assert 2*(121-k)-k*(k-1)>2*(n-k)*(k-1)
    a=n-3
    assert 3+6*a+3<81
print("Secant bounds through size 26 verified.")
