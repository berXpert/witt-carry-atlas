"""RR15. Audit all RR14 grid differences and the selector equations."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]


def rank(rows):
    pivots = {}
    for row in rows:
        for i in range(len(row)):
            t = row[i] % 3
            if not t:
                continue
            if i not in pivots:
                pivots[i] = [t*a % 3 for a in row]
                break
            row = [(a-t*b) % 3 for a,b in zip(row,pivots[i])]
    return len(pivots)


def audit(rows, grid):
    tests = [{tuple(map(int,p)):int(w) for p,w in
              (s.split(':') for s in line.split())} for line in rows]
    sites = sorted(grid.intersection(set().union(*tests)))
    assert len(sites) == 14
    cells = defaultdict(list)
    factors = []
    for p in sites:
        x,a,q,d = p[0],p[1],p[8],(p[5]-p[22])%3
        assert x and d and (a+x)%3 == 0
        cells[x,d,q].append(p)
        factors.append((a,a*x,a*d,a*q))
    assert sorted(map(len,cells.values())) == [2,2,2,2,3,3]
    directions = set()
    for group in cells.values():
        for p,r in combinations(group,2):
            du = (p[14]-r[14])%3
            assert du
            directions.add(tuple((i-j)*du%3 for i,j in zip(p,r)))
    v, = directions
    assert v[14] == 1 and len(v) == 30
    for group in cells.values():
        p = group[0]
        assert all(tuple((i+t*j)%3 for i,j in zip(p,v)) in grid for t in range(3))

    matrix = [[f*test.get(p,0)%3 for f,p in zip(column,sites)]
              for column in zip(*factors) for test in tests]
    kernel = [tuple(int(p in g) for p in sites) for g in cells.values()]
    kernel.append(tuple(p[14] for p in sites))
    assert all(sum(a*b for a,b in zip(row,z))%3 == 0 for z in kernel for row in matrix)
    assert rank(matrix) == rank(kernel) == 7
    return ''.join(map(str,v))


path = root/'rr14/rows.txt'
run_path(str(root/'rr14/review/check.py'))['audit'](path)
grid = {tuple(map(int,p)) for p,h,_,_ in
        (line.split() for line in (root/'rr8/image/rows.txt').read_text().splitlines())
        if h=='32808'}
rows = path.read_text().splitlines()
assert len(rows) == 9 and len(grid) == 26244
for i in range(3):
    v = audit(rows[3*i:3*i+3],grid)
    print('triple',i+1,'direction',v,'selector rank 7, nullity 7')
