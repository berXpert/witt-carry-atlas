"""Check delayed row derivatives and the 506 witness with independent ghost jets."""
import sys
from subprocess import check_output
from functools import lru_cache
if not __debug__:
    raise RuntimeError('enable assertions')


@lru_cache(None)
def read(w):
    m=3**(len(w)//2)
    assert 8*m<65536 and len(w)%2==1
    A,B=check_output([sys.argv[1]],input=f'{w} {8*m} 2\n',text=True).split()
    assert len(A)==len(B)==8*m+1
    return list(map(int,A[2*m:])),list(map(int,B[4*m:]))


def lead(a):
    return next((i for i,c in enumerate(a) if c),len(a))


def deriv(a):
    return [i*x%3 for i,x in enumerate(a)]


def mul(a,b):
    n=min(len(a),len(b))
    def pack(v):
        return int.from_bytes(b''.join(i.to_bytes(4,'little') for i in v[:n]),'little')
    assert 4*n<2**32
    p=((pack(a)*pack(b))%(1<<(32*n))).to_bytes(4*n,'little')
    return [int.from_bytes(p[i:i+4],'little')%3 for i in range(0,len(p),4)]


def add(a,b):
    return [(x+y)%3 for x,y in zip(a,b)]


def scale(c,a):
    return [c*i%3 for i in a]


def inv(a):
    assert a[0]
    v=[a[0]]
    for i in range(1,len(a)):
        v.append(-a[0]*sum(a[i-j]*c for j,c in enumerate(v))%3)
    return v


def jets(w):
    m=3**(len(w)//2)
    a,b=read(w)
    s=b[0]
    assert s
    a,b=scale(s,a[:4*m]),scale(s,b[:4*m])
    d=lead(deriv(a))
    F=add(b,scale(-1,mul(a,a)))
    D=mul(deriv(b)[d:],inv(deriv(a)[d:2*m+d]))
    K=add(mul(add(b,F),D),mul(a,F))
    A3=mul(a,mul(a,a))
    W=add([(F[i//3] if i%3==0 else 0) for i in range(2*m,4*m)],
          scale(-1,mul(A3,add(mul(b,b),mul(F,F)))))
    assert len(K)==len(W)==2*m
    return a[0],d,K,W


def loss(w):
    h=3**(len(w)//2)
    A,B=read(w)
    for a in (1,2):
        z=(B[0]-a)%3
        if not z:continue
        t=w+str(a)+str(3-z)
        X,Y=read(t)
        d=lead(deriv(A))
        assert d==h+1
        u=lead(deriv(X))-3*h
        v=lead(deriv(Y))-3*h
        assert 0<u<=h+10<v
        assert u==1+(lead(jets(w)[2]) if B[0] else lead(B))
        print('loss',t,h,u,v)


def example():
    w='111111111'
    assert lead(read(w)[1])==87
    x,d,K,W=jets(w+'12')
    y,e,L,Z=jets(w+'1211')
    assert (x,d,lead(K),K[261],lead(W),W[261])==(1,245,261,1,261,2)
    assert (y,e,lead(L),L[747])==(2,731,747,1)
    assert L[486:786]==scale(x,add(W,scale(-1,K)))[:300]
    X=read(w+'121121')[0]
    assert lead(deriv(X))-2430==506
    print('example',d,lead(K),lead(W),lead(L),lead(deriv(X))-2430)


example()
for suffix in ('','11','21','22','2112','2121','2212','2221','211211'):
    loss('211112122'+suffix)
