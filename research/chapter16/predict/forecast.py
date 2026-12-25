"""Add zero-block certificates to the two-unit forecasts."""
import ast
import sys
from candidates import load, bound, neg

def zero_blocks(t,n):
    out={}
    for w,(d,e,p,q) in t.items():
        if len(w)!=n or not w.startswith('122'):continue
        v=neg(w)
        D,E,P,Q=t[v]
        def clear(z,a,b):
            return 3*b>4*a and bound(t,z,0)>3*a and bound(t,z,1)>4*a
        if d!=D and clear(w,d,e) and clear(v,D,E):
            for c in '12':out[w+'0'+c]='depth'
        def seed(z,a,b,x,y):
            m=max(x,y)
            return (b==2*a and 2*a<m<3*a and bound(t,z,0)>2*a+m
                    and bound(t,z,1)>=8*a and bound(t,z,2)>=12*a)
        if (d==D and seed(w,d,e,p,q) and seed(v,D,E,P,Q)
            and (p<q)!=(P<Q) and max(p,q)!=max(P,Q)):
            out[w+'0'+('1' if p<q else '2')]='return'
    return out

if __name__=='__main__':
    t=load(sys.argv[1],11)
    with open(sys.argv[2]) as f:
        for i in range(5,12):
            n,j,k,words=next(f).split(maxsplit=3)
            assert int(n)==i
            alerts=dict.fromkeys(ast.literal_eval(words),'jet')
            assert len(alerts)==int(k)
            alerts.update(zero_blocks(t,i))
            for w in sorted(alerts): print(w,alerts[w])
