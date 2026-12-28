"""First H corrections at offsets 54-81/3^h, h positive."""
import sys
sys.path.insert(0,'../contact30')
from periods import slots,orient
from domain import selections,data
from decoder import conflicts
from check import p
from contextlib import redirect_stdout
from io import StringIO
from collections import Counter


def paths():
    with redirect_stdout(StringIO()):
        a=list(selections())
    return a


def correction(w,H=9):
    A,B=slots(w[:9])
    x=A[0]
    history=[]
    for a,b in zip(map(int,w[9::2]),map(int,w[10::2])):
        history.append((A,B,a,b))
        A,B=p.advance(A,B,a,b)
    s=B[0]
    U,V={0:-x,1:s},{0:s,1:x}
    d=len(history)-2
    D=[0]*H
    for i in reversed(range(len(history))):
        A,B,a,b=history[i]
        z=(B[0]-a)%3
        u,v=U.get(d-i,0),V.get(d-i-1,0)
        assert min(U,default=d)+i>=d and min(V,default=d)+i+1>=d
        P=A[1:]+[0]*H
        W=[(q+a*x*r)%3 for r,q in zip(P,B[1:]+[0]*H)]
        for j in range(H):
            c=P[0]**2 if not j else -P[0]*P[j]
            f=W[0]**2 if not j else -W[0]*W[j]
            l=z if not j else W[j-1]
            D[j]=(D[j]+u*(-a*b*z*c-b*f)+v*(-a*c+b*z*l))%3
        U,V=p.row_back(U,V,a,b,z,x)
    assert min(U,default=d+1)>d and min(V)==d
    return tuple(D),U,V,d


def insert(w):
    return w[:-12]+orient(int(w[-12]),'2211')+w[-12:]


def seeds():
    from initial import initial
    from seeds import extend,pairs,cube,mul

    for state in initial():
        rows=[]
        for A,B in state:
            for a,b in pairs:
                P,Q=extend(A,B,9,a,b)
                for c,d in pairs:
                    X,Y=extend(P,Q,27,c,d)
                    # At 133 and 134 only the fourth power at relative 108 contributes.
                    U=bytes((q-c*r)%3 for q,r in zip(Q,mul(P,P,45)))
                    tail=mul(cube(U,27),U,27)
                    Y+=bytes(d*v%3 for v in tail[25:])
                    rows.append((X[81:],Y[81:]))
        key=tuple(rows)
        yield key


def linear(A,B,U,V,d):
    out=[0]*54
    for row,coeff in ((U,A),(V,B)):
        for k,c in row.items():
            m=3**(k-d)
            for r in range(0,54,m):
                out[r]=(out[r]+c*coeff[r//m])%3
    return out


def combine(L,D):
    v=L.copy()
    for k,a in zip((27,45,51,53),D):
        v[k]=(v[k]+a)%3
    return v+list(D[4:])
