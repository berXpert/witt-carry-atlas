"""Necessary incidence conditions on the excess of an optimal RR13 triple."""
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

directions = [v for v in product(range(3), repeat=3) if next(filter(bool, v), 0)==1]
lines = [[i for i, v in enumerate(directions) if sum(x*y for x,y in zip(v,t))%3==0]
         for t in directions]
assert len(directions)==len(set(map(tuple, lines)))==13
assert all(len(line)==4 for line in lines)

data = Path(__file__).resolve().parents[2]/'rr12/bounds/expected.txt'
costs = {}
for line in data.read_text().splitlines():
    key, *rest = line.split()
    if len(key)==3 and key.isdigit():
        costs[tuple(map(int,key))] = tuple(map(int,rest))
assert set(costs)==set(directions)
assert costs[1,0,0]==(0,0,15)
costs[1,0,0] = (9,6,15)  # See the accompanying proof.
assert all(r+g==d for r,g,d in costs.values())
R,G = ([costs[v][j] for v in directions] for j in range(2))
assert sum(R)==9*23 and sum(G)==9*14-6
print("required incidences on R and G",sum(R),sum(G))


def feasible(weights, n):
    # In the two-dimensional family on each line, a site occurs 0 or 3 times.
    for line in lines:
        total = sum(weights[i] for i in line)
        if total%3 or total>3*n:
            return False
    return True


assert feasible(R,23)
patterns = Counter()
for excess in combinations_with_replacement(range(13),6):
    counts = Counter(excess)
    if feasible([w+counts[i] for i,w in enumerate(G)],14):
        patterns[tuple(sorted(counts.values(), reverse=True))] += 1
assert patterns=={(4,1,1):5, (3,1,1,1):19, (2,1,1,1,1):7}
for shape, count in sorted(patterns.items()):
    print("grid excess",shape,"passes incidence filter",count)
