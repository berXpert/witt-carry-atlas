"""Predict six endings from u, six digits before the target."""
from pref import *
from concurrent.futures import ThreadPoolExecutor
from subprocess import check_output
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'predict'))
from candidates import bound
ends=('11122','11222','12201','21102','22111','22211')
def evaluate(w):
    cap={7:350,11:3000,13:8100,15:24000,17:71000}[len(w)]
    vals=list(map(int,check_output([sys.argv[1],w,str(cap)],text=True).split()))
    t={w[:i+1]:(v,)for i,v in enumerate(vals[:-4])}
    d,e,x,y,j=vals[-5:]
    assert 3*e==5*d and 0<=3*j<2*d and ((x+y)%3==0)==(j>0)
    assert all(2*bound(t,w,i)>=k*d for i,k in enumerate((10,15,30,90)))
    return d,j
if __name__=='__main__':
    us=[z[:-1] for n in map(int,sys.argv[2:]) for z in roots(n)]
    vs=[w for u in us for w in (u,neg(u))]
    with ThreadPoolExecutor(max_workers=5) as pool:t=dict(zip(vs,pool.map(evaluate,vs)))
    for u in us:
        d,j=t[u]
        D,J=t[neg(u)]
        assert d==D
        for s in ends:
            m,k=(39,1) if '0' in s else (45,3)
            print(u+'0'+s,d,j,J,m*d+k*j,m*d+k*J,k*(J-j))
