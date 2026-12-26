"""Original descent question, using signed orders only."""
from pathlib import Path
import sys
D=Path(sys.argv[1])
for n in range(1,10):
    a=[tuple(map(int,row.split())) for row in (D/f'atlas{n}').read_text().splitlines()]
    b=[tuple(map(int,row.split())) for row in (D/f'atlas{n+3}').read_text().splitlines()]
    count=0
    for i,(d,e,p,q) in enumerate(a):
        if i%3==0 or 2*d!=e:continue
        count+=1
        for sign,offset in [(1,4),(-1,8)]:
            x,y=b[i*27+offset][:2]
            assert y==6*d and 6*d<=x<9*d
            assert (x>y)==(sign==(-1 if p>q else 1))
    print(n,count,sum(x>y for x,y,_,_ in b))
