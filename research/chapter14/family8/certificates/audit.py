"""Reproduce all arithmetic checks, including progression membership."""
from verify import verify, require
from progression import family, octics
from pathlib import Path
import json
base=Path(__file__).parent
expected=['a13','a14','a15','f20','f22','f24','f26','f28','f30']
total=0
for name in expected:
    path=base/(name+'.json')
    m,n,p,q,H=verify(path)
    require(octics(m,n)==(11*p,23*q))
    if name.startswith('f'):
        k=int(name[1:])
        a,d,t,L=family(k)
        j,r=divmod(m-a,d)
        require(j>=0 and r==0 and n==t)
        require((n**8+11)%L==0 and (p-1)%L==0)
        print('     m0, step, j:',a,d,j)
    total+=sum(map(len,json.loads(path.read_text())[2:]))
print('All 9 passed. Total elliptic certificate steps',total)
