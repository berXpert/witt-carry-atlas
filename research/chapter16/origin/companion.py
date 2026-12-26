"""Compare the descending branch and its equal-order sibling followed by zero."""
from collections import Counter
from pathlib import Path
import sys
D=Path(sys.argv[1])
A={}
for n in range(1,13):
    A[n]=[tuple(map(int,l.split())) for l in (D/f'atlas{n}').read_text().splitlines()]
    assert len(A[n])==3**n
C=Counter()
for n in range(1,9):
    for i,(m,h,p,q) in enumerate(A[n]):
        if not i%3 or 2*m!=h:continue
        b=1 if p>q else 2
        d=A[n+3][27*i+4*(3-b)][0]
        assert A[n+3][27*i+4*b][:2]==(6*m,6*m)
        z=A[n+4][81*i+12*b][0]
        assert min(d,z)<=7*m and (min(d,z)==7*m or d==z)
        C[(d>7*m)-(d<7*m),(z>7*m)-(z<7*m)]+=1
for key,count in sorted(C.items()):print(*key,count)
