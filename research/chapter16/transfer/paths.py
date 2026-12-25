"""Direct finite checks on four paths. Optional argument is number of returns."""
from pathlib import Path
import sys
from runpy import run_path
S=run_path(str(Path(__file__).resolve().parents[1]/'symmetry'/'check.py'))
rows,neg,square,order=(S[k] for k in ('rows','neg','square','order'))

def path(w,d,m,gap,fast,steps):
    for i in range(steps+1):
        cap=4*d
        pair={}
        for v,a,b in rows(len(w),cap,{w,neg(w)}):
            assert order(a)==d and order(b)==2*d
            x=square(a,cap)
            pair[v]=tuple(order([(u+c*r)%3 for u,r in zip(b,x)]) for c in (-1,1))
        for v,r,s in [(w,m,fast),(neg(w),m+gap,neg(fast))]:
            assert pair[v]==((2*d,r) if s=='1' else (r,2*d))
        print(w,d,pair[w],pair[neg(w)],gap,flush=True)
        w,fast,d,m=w+'0'+fast,neg(fast),2*d,m+4*d

if __name__=='__main__':
    steps=int(sys.argv[1]) if len(sys.argv)>1 else 2
    assert steps>=0
    for args in [('1222111',54,141,4,'1'),('122111111',162,426,-15,'1'),
                 ('122211212',162,423,10,'2'),('122112211',162,411,-4,'2')]:
        path(*args,steps)
