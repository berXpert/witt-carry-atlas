"""Freeze a two-step branch map using only the length-13 failure rows."""
from itertools import product
from pathlib import Path
def neg(w):return w.translate(str.maketrans('12','21'))
def roots():
    for l in Path(__file__).resolve().parents[1].joinpath('predict/results.txt').read_text().splitlines():
        w,_,*t=l.split()
        if len(w)==13:yield w,tuple(map(int,t[:6]))
def forecasts():
    for w,(d,D,p,q,P,Q) in roots():
        assert (p<q)!=(P<Q)
        a='1' if p<q else '2'
        b=neg(a)
        def side(x,m):
            return {'0'+a:(4*x,4*x+m),'0'+b:(4*x,6*x),a+a:(6*x,min(5*x+m,8*x)),a+b:(6*x,7*x)}
        l,r=side(d,max(p,q)),side(D,max(P,Q))
        for n in (1,2):
            for ss in product('012',repeat=n):
                s=''.join(ss)
                k=s.replace(a,'a').replace(b,'b')
                yield w+s,k,*l.get(s,(0,0)),*r.get(s,(0,0))
if __name__=='__main__':
    for row in forecasts():print(*row)
