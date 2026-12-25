"""Check every proper prefix and both endpoint orders. Python 3.10+."""
from pathlib import Path
import subprocess
import sys
from forecast import predictions,neg

folder=Path(sys.argv[1])
folder.mkdir(exist_ok=True)
for w,h,d,m,M,g in predictions(6):
    def read(z):
        path=folder/('p7-'+z)
        if len(sys.argv)>2:
            path.write_text(subprocess.check_output([sys.argv[2],z,str(max(m,M)+1)],text=True))
        lines=path.read_text().splitlines()
        assert len(lines)==len(z)
        for n,line in enumerate(lines,1):
            v,a,e,p,q=line.split()
            assert v==z[:n]
            a,e,p,q=map(int,(a,e,p,q))
            assert min(p,q)==min(2*a,e) and (p!=q)==(e==2*a)
            yield a,e,p,q
    for n,((a,e,p,q),(A,E,P,Q)) in enumerate(zip(read(w),read(neg(w)),strict=True),1):
        if n<len(w):
            assert (p,q)==(Q,P)
            if n>8:
                r=54*3**((n-9)//2)
                if n%2:
                    assert (a,e,min(p,q),max(p,q))==(3*r,6*r,6*r,7*r)
                else:
                    assert (a,e,p,q)==(6*r,9*r,9*r,9*r)
        else:
            assert a==A==d and e==E==2*d and M-m==g!=0
            assert (p,q,P,Q)==((2*d,m,M,2*d) if w[-1]=='1' else (m,2*d,2*d,M))
    print(w,h,d,m,M,g)
