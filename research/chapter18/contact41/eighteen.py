"""Pair induction at d=729. Skip zero terms in polynomial products."""
import sys
from itertools import product
from collections import Counter
sys.path[:0]=['../contact40','../contact39']
import sixteen,fourteen


def sparse(a,b):
    r=[0]*len(a)
    right=[(j,y) for j,y in enumerate(b) if y]
    for i,x in enumerate(a):
        if x:
            for j,y in right:
                if i+j>=len(r):break
                r[i+j]+=x*y
    return [v%3 for v in r]


def table(n):
    counts=Counter()
    for digits in product((1,2),repeat=n):
        result=sixteen.solve(digits)
        if result:
            yield ' '.join([''.join(map(str,digits)),*map(str,result)])
            counts[result[:2]]+=1
    yield str(sorted(counts.items()))


sixteen.mul=fourteen.mul=sparse
assert list(table(11))==open('../contact40/sixteen.txt').read().splitlines()
for row in table(13):print(row)
