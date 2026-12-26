"""Check both short expansions in units of d/72, avoiding fractional degrees."""
from itertools import product
from pathlib import Path
import sys

from select_stems import seeds, derive, state, add, power


def inputs(root, n, d):
    if n >= 8:
        yield from seeds(root, n)
        return
    for prefix in ('1202', '2102'):
        for tail in product('12', repeat=n-4):
            w = prefix + ''.join(tail)
            yield w, *derive.ghost(w, 4*d)


for n in (4, 6, 8, 10, 12):
    d = 8*3**((n-4)//2)
    checked = set()
    for w, a, b in inputs(Path(sys.argv[1]), n, d):
        if w[3] != '2':
            continue
        r,h,c,j,l,u,v = state(w)
        z = add(3*d, (1,b), (-r,power(a,2,3*d)))
        if w[0] == '2':
            A = [(0,1),(24,u),(27,-1),(30,v)]
            Z = [(0,1),(6,h),(12,c),(14,j),(15,-h),(16,l)]
        else:
            A = [(0,1),(9,1),(18,-1),(24,u),(27,1+u),(30,-u-v)]
            Z = [(0,-1),(6,h),(9,h),(12,-h-c),(14,j),(15,j+c),(16,-j-l)]
        for row, terms, start, limit in [(a,A,d,30),(z,Z,9*d//4,16)]:
            actual = {(i-start)*72:x for i,x in row.items() if (i-start)*72<=d*limit}
            expected = {i*d:x%3 for i,x in terms if x%3}
            assert actual == expected, (w,start,actual,expected)
        checked.add(w)
    assert len(checked) == 2**(n-3)
    print(n, len(checked))
