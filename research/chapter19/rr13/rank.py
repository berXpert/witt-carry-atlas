"""Direct rank of cubic restriction to the exhibited RR13 union."""
from itertools import combinations_with_replacement
from math import prod
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')

tokens = Path(__file__).with_name('rows.txt').read_text().split()
sites = sorted({tuple(map(int,token.split(':')[0])) for token in tokens})
assert len(sites)==37
basis = {}
for degree in range(4):
    for term in combinations_with_replacement(range(30),degree):
        v = [prod(p[i] for i in term)%3 for p in sites]
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                basis[i] = [v[i]*a%3 for a in v]
                break
            v = [(a-v[i]*b)%3 for a,b in zip(v,basis[i])]
assert len(basis)==34
print('Cubic restriction rank 34 on 37 sites, test space dimension 3')
