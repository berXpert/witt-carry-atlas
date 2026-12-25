"""Ten-digit retrospective indicator. Do not count a truncated equality as a prediction."""
from pref import *
from subprocess import check_output
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'predict'))
from candidates import bound
def evaluate(v):
    w=v[:-5];b=v[-5]
    assert v==w+b+'0'+b+b+'0'
    vals=list(map(int,check_output([sys.argv[1],w,'14000',b]).split()))
    d,e,x,m,n=vals[-5:]
    s=d//2
    t={w[:i+1]:(a,) for i,a in enumerate(vals[:-4])}
    assert (d,e,m)==(2*s,4*s,5*s)
    W=[bound(t,w,j) for j in range(3)]
    assert all(z>=k*s for z,k in zip(W,(9,18,27)))
    j=n-10*s
    assert j>=0 and n<14000
    return x,j,9*j if 9*j<6*s else None
if __name__=='__main__':
    for h in (13,17,19,21,23):
        for v in roots(h):
            print(h,v[:-5],evaluate(v),evaluate(neg(v)),flush=True)
