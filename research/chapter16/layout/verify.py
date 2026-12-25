"""Check selected layouts with ordinary elimination on packed byte rows."""
from math import prod
from pathlib import Path
import sys
from layout import table
import numpy as np

def rank(matrix):
    if len(matrix)>matrix.shape[1]:
        matrix=matrix.T
    reduce=bytes(i%3 for i in range(256))
    pivots={}
    width=matrix.shape[1]
    for a in matrix:
        r=a.tobytes()
        while (s:=r.lstrip(b'\0')):
            i=width-len(s)
            v=int.from_bytes(r,'little')
            if i not in pivots:
                pivots[i]=int.from_bytes((s[0]*v).to_bytes(width,'little').translate(reduce),'little')
                break
            r=(v+(3-s[0])*pivots[i]).to_bytes(width,'little').translate(reduce)
    return len(pivots)


t=table(sys.argv[1])
assert t.shape==(59049,10)
cols=[np.ones(len(t),dtype=np.uint8), *t.T]
p=Path(__file__).with_name('profiles.txt')
for line in p.read_text().splitlines():
    n,_,group,*rest=line.split()
    if n!='10' or group not in ('1234','12345','single','both'):
        continue
    k=10 if group in ('single','both') else len(group)
    left=cols[:k+1]
    right=cols if group=='both' else [cols[0],*cols[k+1:]]
    R,S,T=[list(map(int,r.split(','))) for r in rest[-3:]]
    for j in range(11):
        a=3**j
        # Build block matrices independently, without reshaping the output axes.
        blocks=[[(x*y%3).reshape(a,-1) for y in right] for x in left]
        flat=[m for row in blocks for m in row]
        assert rank(np.hstack(flat))==R[j]
        assert rank(np.vstack(flat))==S[j]
        assert rank(np.block(blocks))==T[j]
    print(group,'ok',flush=True)
