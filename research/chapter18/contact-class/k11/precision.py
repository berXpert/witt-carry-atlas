"""Pull a contact test back across approximate pair calculations."""
import sys
sys.path[:0]=['k10','k9','k8','k7','k5']
from build23 import inputs,np,slots,words,contact
from contact23 import table,save
from collections import Counter
from functools import lru_cache


def certify(x,s,t,r,k):
    # Start at eleven units. Both input errors have surplus k.
    m=243
    e=f=k
    steps=[]
    for p,q in zip(map(int,t[::2]),map(int,t[1::2])):
        s=(s-p)%3
        g=min(e,f)
        cap=min(3*m,r+1)
        if m<=2187:
            # Deviations from the linear formula, including truncation.
            u=min(cap,g+2*m//3)
            v=min(cap,3*e+2*m,2*m+g)
        else:
            # Skip the nonlinear terms outright.
            u,v=m//3,m
        steps.append((p*x,q*s,u,v))
        e,f=min(3*e,f if q*s else cap,e if (1+q*s)%3 else cap,u),min(3*g,v)
        m*=3
    assert m==177147 and s and r<m//3
    a=np.array([2*x,s]+[0]*6)%3
    b=np.array([s,x]+[0]*6)%3
    def safe(c,d):
        return not c.any() or d*3**int(np.flatnonzero(c)[0])>r
    for p,q,u,v in reversed(steps):
        if not (safe(a,u) and safe(b,v)):
            return False
        assert a[-1]==b[-1]==0
        a,b=(p*(1+q)*a+np.roll(a,1)+p*np.roll(b,1))%3,(q*a+np.roll(b,1))%3
    return safe(a,k) and safe(b,k)


@lru_cache(None)
def required(x,s,t,r):
    l,h=0,243
    assert certify(x,s,t,r,h),(x,s,t,r)
    while h-l>1:
        k=(l+h)//2
        if certify(x,s,t,r,k):
            h=k
        else:
            l=k
    assert certify(x,s,t,r,h)
    return h


def tests(R):
    for p in words(9):
        A,B=inputs(R,p,1)
        low=table()['allStates'][save(A,B)[1]]
        exact=table()['smallStates'][save(A,B,True)[1]]
        assert low[0]==exact[0] and low[1].keys()==exact[1].keys()
        for t,(r,c) in exact[1].items():
            if low[1][t][1]:
                assert [r,c]==low[1][t]
                continue
            assert c and r>=729
            a,b=slots(p+t[:2])
            yield p+t,r,c,required(a[0],b[0],t[2:],r)


if __name__=='__main__':
    R=np.fromfile(sys.argv[1],'u1').reshape(320,512,648)
    cases=list(tests(R))
    assert len(cases)==2048
    with open(sys.argv[2],'w') as out:
        for case in cases:
            print(*case,file=out)
    print('positive tail',len(cases))
    print('offsets',sorted(Counter(c[1] for c in cases).items()))
    print('sufficient surplus',sorted(Counter(c[3] for c in cases).items()))
