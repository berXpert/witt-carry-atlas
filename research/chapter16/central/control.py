"""Synthetic triangular maps with the known edge ranks but low cost."""
from itertools import product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'high'))
from check import rank

for n in (9,10):
    t=[]
    for w in product(range(3),repeat=n):
        y=[(-1)**(n-k)*x for k,x in enumerate(w)]
        y[4]+=prod(1+u+u*u for u in (w[0]*w[2],w[1]*w[3]))
        y[-1]+=(-1)**n*w[0]*w[1]*prod(x*x for x in w[2:-1])
        t.append(bytes(v%3 for v in y))
    assert len(set(t))==3**n
    r=[rank(t,j) for j in range(1,n+1)]
    assert r[:2]==[3,9] and r[-1]==n
    assert all(j+2<=r[j-1]<=j+11 for j in range(1,n))
    assert r[4:-1]==list(range(7,n+2))
    print(n,*r)
