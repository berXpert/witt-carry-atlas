"""Check the finite inputs to the scalar measurement obstruction in section 6."""
from itertools import combinations
from math import comb
from pathlib import Path


def difference(a,b):
    return {405+i:(x-y)%3 for i,(x,y) in enumerate(zip(a,b)) if x != y}


def step(d,h):
    # Substitute t + t^(1+h) modulo t^432 into an absolute difference.
    out = {}
    for i,c in d.items():
        for j in range(1+(431-i)//h):
            k = i+j*h
            out[k] = (out.get(k,0)+c*comb(i,j))%3
    return {k:v for k,v in out.items() if v}


def check(file):
    groups = []
    for line in Path(file).read_text().splitlines():
        if line.startswith('joint '):
            break
        key = line.split()[0]
        if len(key) == 7 and key.isdigit():
            groups.append([])
        elif len(key) == 27:
            groups[-1].append(tuple(map(int,key)))
    assert list(map(len,groups)) == [2,2,3,3,3]
    for g in groups:
        assert len({(x[0]-x[9])%3 for x in g}) == len(g)
        assert any(set(difference(a,b)) == {405} for a,b in combinations(g,2))
    a,b,c = groups[2]
    assert difference(b,a) == {405:1,411:1}
    assert difference(c,a) == {405:2,411:1}
    for h in range(1,7):
        d = step({411:1},h)
        assert d.pop(411) == 1
        assert min(d) == 411+3*h and all(k%3 == 0 for k in d)
    for g in groups[3:]:
        a,b = next((x,y) for x,y in combinations(g,2) if x[0] == y[0])
        d = difference(a,b)
        assert set(d) == {414,426,429}
        assert d[414] == d[429] == 3-d[426]
        assert 429 not in step(d,1)
    print('5 fibers, 13 points, 6 triangular pivots, 2 collisions at 429')


if __name__ == '__main__':
    import sys
    check(sys.argv[1] if len(sys.argv)>1 else '../lifts27/expected.txt')
