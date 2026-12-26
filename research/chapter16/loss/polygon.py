"""Exact ranks for regular hexagon controls. Digits numbered in word order."""
from pathlib import Path
from itertools import combinations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'alternative'))
from atlas_wire import dense_rank, responses
X=responses(6).T.astype('int16')
for k in [19,20,21]:
    ranks={}
    for r in range(1,7):
        for I in combinations(range(6),r):
            axes=I+tuple(i for i in range(7) if i not in I)
            A=X[:,2:k+1].reshape((3,)*6+(-1,)).transpose(axes).reshape(3**r,-1)
            ranks[''.join(str(i+1) for i in I)]=int(dense_rank(A))
    print(k,'minimum by size',*[min(v for s,v in ranks.items() if len(s)==r) for r in range(1,7)])
    for order in ['123456','132456']:
        triples=[''.join(sorted((order*2)[i:i+3])) for i in range(6)]
        print(order,[(t,ranks[t]) for t in triples])
    if k==20:
        assert all(v>=min(3**len(s),9) for s,v in ranks.items())
        assert {s:v for s,v in ranks.items() if len(s)==3 and v<27}=={'126':26}
