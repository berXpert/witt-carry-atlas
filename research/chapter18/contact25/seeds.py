"""Classify the initial and small re-entry jets. Arithmetic adapted from contact22."""
import sys
from subprocess import check_output
from functools import lru_cache
from itertools import product
from collections import Counter
sys.path.insert(0,"../blocks")
from predict import slots, words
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
    while len(v)<len(a):
        n=min(2*len(v),len(a))
        v += [0]*(n-len(v))
        y=mul(v,a[:n])
        y[0]=(y[0]-2)%3
        v=scale(-1,mul(v,y))
    assert mul(v,a)==[1]+[0]*(len(a)-1)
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


def classify(t,delta):
    h=3**(len(t)//2)
    x,d,K,W=jets(t)
    assert d==h+delta
    k,v=lead(K),lead(W)
    assert 0<delta+k<5*h//3 and k<2*h
    if min(k,v)<h:
        if v<k:
            return 'W'
        assert k<v
        if v>=h:
            return 'K'
        while v>k:
            k,v,h=2*h+k,3*v,3*h
        assert v<k,(t,k,v)
        return 'cross'
    r=1+lead(add(W,scale(-1,K))[h+1:])
    l=1+lead(W[h+1:])
    assert r<2*h//3 and 3*l>r
    return 'offset'


def check():
    counts=Counter()
    print('word x beta delta dB U0 U1 V0 seeds-at-loss zero-entry')
    for w in words(9):
        A,B=read(w)
        P,Q=slots(w)
        assert (A[0],B[0])==(P[0],Q[0])
        da,db=lead(deriv(A)),lead(deriv(B))
        delta=da-81
        assert -1<=delta<=34 and db>da
        z=B[0]
        # At negative indices -1,-3,-9,-27,-81, list primitive
        # prefixes (U_0,U_1,V_0) admitting completion with U_0=0.
        shape=set()
        for u in range(3):
            # Normalize V0 to one.
            for rest in product(range(3),repeat=7):
                U=(0,u,*rest[:3])
                V=(1,*rest[3:])
                if all(sum(U[i]*A[81-3**(j-i)] + V[i]*B[81-3**(j-i)]*
                           (-1 if i==j else 1) for i in range(j+1))%3==0 for j in range(5)):
                    shape.add(u)
                    break
        entry=[]
        if z:
            kind=classify(w,delta)
            L=add(B,scale(-z,mul(A,A)))
            if lead(L)>=81:
                for b in '12':
                    for tail in ('12','21'):
                        entry.append(classify(w+str(z)+b+tail,delta))
        else:
            kind='zero'
            assert db-da>lead(B) and 0<delta+lead(B)<135
            for tail in ('12','21'):
                entry.append(classify(w+tail,delta))
        label=''.join(map(str,sorted(shape))) or '-'
        counts[kind,label]+=1
        counts.update(('entry',e) for e in entry)
        print(w,A[0],z,delta,db,0,label,1,kind,','.join(entry) or '-')
    print(sorted(counts.items()))


if __name__=='__main__':
    check()
