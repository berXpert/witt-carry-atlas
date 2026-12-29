import sys
sys.path.insert(0,'../contact43')
from compare import inputs


def add(*args):
    out={}
    for c,a,i in args:
        for k,v in a.items():
            if k+i<11502:out[k+i]=(out.get(k+i,0)+c*v)%3
    return {k:v for k,v in out.items() if v}


def mul(a,b,n=810):
    out={}
    for i,v in a.items():
        for k,w in b.items():
            if i+k<n:out[i+k]=(out.get(i+k,0)+v*w)%3
    return {k:v for k,v in out.items() if v}


def power(a,m,n=810):
    t={0:1}
    while m:
        for i in range(m%3):t=mul(t,a,n)
        a={3*k:v for k,v in a.items() if 3*k<n}
        m//=3
    return t


def inv(a,n):
    r={0:a[0]}
    i=1
    while i<n:
        i*=3
        r=mul(power(r,3,n),power(a,2,n),n)
    return r


def jets(X,U,Y,b,j):
    x={i:v for i,v in enumerate(X) if v}
    u={i:v for i,v in enumerate(U) if v}
    a=min(i for i in x if i%3)
    d={i-a:i*v%3 for i,v in x.items() if i%3 and i<a+100}
    du={i+108-a:i*v%3 for i,v in enumerate(Y) if v and i%3 and i+108<a+162}
    # dU/dX = b x + dY/dX
    D=add((b,x,0),(1,mul(du,inv(d,162),162),0))
    r=mul(mul(power(u,3),D,162),inv(add((b,power(x,3),0),(j,mul(u,D),108)),162),162)
    denom=add((1,power(u,9),0),(1,mul(power(x,9),power(u,6)),648),(b*j,mul(power(x,18),r),648))
    Q=add((b,power(x,405,11502),0),(-1,power(x,432,2754),8748),(-1,mul(power(x,243,2754),power(u,81,2754),2754),8748),(1,mul(power(x,459),inv(denom,810)),10692))
    e=mul(power(u,9),d,100)
    E={i:-v*(a+i)%3 for i,v in e.items() if (a+i)%3}
    return 13932+a,E,Q


def read(path):
    from itertools import product
    with open(path,'rb') as f:
        for z in range(320):
            for p in product('12',repeat=5):
                for b in (1,2):
                    Y=f.read(216)
                    X,U=f.read(270),f.read(162)
                    assert len(U)==162 and U[0]==b and not any(X[1:54])
                    yield '0'*z+''.join(p)+'0',b,X,U,Y
        assert not f.read()


if __name__=='__main__':
    T=dict(inputs(sys.argv[2]))
    checked=0
    for prefix,b,X,U,Y in read(sys.argv[1]):
        if len(prefix)>6:continue
        for w,(k,e,q) in T.items():
            if w[:6]==prefix and int(w[6])==b:
                l,f,r=jets(X,U,Y,b,int(w[12]))
                assert k==l
                assert all(f.get(i)==e.get(i) for i in range(100))
                assert all(r.get(i)==q.get(i) for i in range(25586-k))
                checked+=1
    assert checked==16
    print('controls',checked)
