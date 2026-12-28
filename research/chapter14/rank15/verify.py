"""C14.134. Use the observed arithmetic rectangle as the only game input."""
import sys
from itertools import combinations_with_replacement
sys.path.insert(0,'research/chapter14/rank13')
from query import Counter, Path, costs, product

data = Path(sys.argv[1]).read_text().splitlines()
rect, = [r for r in data if r.startswith('observed ')]
A = [tuple(map(int,r.split(', '))) for r in rect.split('[')[1][:-1].split('; ')]
assert len(A)==12 and all(len(r)==4 for r in A)
assert costs(tuple(zip(*A)),12,range(4))==(7,5)
print('Arithmetic rectangle: fixed 7, adaptive 5.')

# Independent test of the plane bound through m=16. Normalize three
# independent points to a basis, then add an unordered multiset.
P = [p for p in product(range(3),repeat=3) if any(p) and next(x for x in p if x)==1]
lines = [{i for i,q in enumerate(P) if sum(a*b for a,b in zip(p,q))%3==0}
         for p in P]
basis = tuple(P.index(v) for v in [(1,0,0),(0,1,0),(0,0,1)])
assert len(P)==len(lines)==13
for n in range(3,10):
    scores = Counter()
    for extra in combinations_with_replacement(range(13),n-3):
        L = basis+extra
        M = max(Counter(L).values())
        heavy = [line for line in lines if sum(i in line for i in L)>=M+3]
        assert len(set().union(*heavy))<13
        scores[len(heavy)] += 1
    print('Plane weight',n,'by heavy line count',sorted(scores.items()))
