"""Post-census forecasts for 12220220. Direct sampling only on request."""
from candidates import neg,bound,load
from pathlib import Path
from subprocess import check_output
import sys

def forecast(folder):
    t=load(folder,12)
    for line in Path(__file__).with_name('results.txt').read_text().splitlines():
        if not line.startswith('12220220'):continue
        w,_,d,D,p,q,P,Q,*flags=line.split()
        d,D,p,q,P,Q=map(int,(d,D,p,q,P,Q))
        m,M=max(p,q),max(P,Q)
        assert d==D and (p<q)!=(P<Q)
        b='1' if p<q else '2'
        strict=all(k<3*d and bound(t,v,0)>2*d+k and bound(t,v,1)>=8*d
                   and bound(t,v,2)>=12*d for v,k in [(w,m),(neg(w),M)])
        yield w+'0'+b,2*d,m+4*d,M+4*d,'return' if strict else 'extrapolation'
        if strict and b==w[-1]:
            yield w[:-1]+neg(b)+b+neg(b),3*d,3*m,3*M,'replacement-guess'

cases=list(forecast(sys.argv[1]))
assert len(cases)==10
for row in cases:print(*row)
if len(sys.argv)>2:
    words=[z for w,*_ in cases for z in (w,neg(w))]
    results={}
    for line in check_output([sys.argv[2],'15','8000'],input='\n'.join(words)+'\n',text=True).splitlines():
        w,d,e,p,q=line.split()
        results[w]=tuple(map(int,(d,e,p,q)))
    for w,d,m,M,kind in cases:
        a,e,p,q=results[w]
        A,E,P,Q=results[neg(w)]
        print(w,kind,(a,e,p,q),(A,E,P,Q), (a,A,e,E,max(p,q),max(P,Q))==(d,d,2*d,2*d,m,M))
