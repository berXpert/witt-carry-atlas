"""Six-pair projection. The longest initial response used by the forecast has 9 units."""
import itertools, subprocess, sys
from functools import lru_cache

def flip(w):
    return w.translate(str.maketrans("12","21"))

def words(k):
    return map(''.join,itertools.product("12", repeat=k))

def advance(A,B,a,b):
    x,z=A[0],(B[0]-a)%3
    V=[(q+a*x*p)%3 for p,q in zip(A[1:],B[1:])]
    P=[x,((A[1] if len(A)>1 else 0)+a-b*z*z)%3]
    for k,v in enumerate(V,1):
        P.append(((A[k+1] if k+1<len(A) else 0)+a*x*A[k]+b*z*v)%3)
    return P,[z]+V+[0]

def slots(w):
    c=int(w[0])
    A,B=[3-c],[c]
    for a,b in zip(w[1::2],w[2::2]):
        A,B=advance(A,B,int(a),int(b))
    return A,B

def quiet(A,B):
    x,s=A[0],B[0]
    return bool(s) and all((s*p+x*s*(s*q+x*p if i else 0)+s*u+x*v)%3==0
           for i,(p,q,u,v) in enumerate(zip(A,B,B[1:]+[0],A[1:]+[0])))

@lru_cache(None)
def short(p):
    n=3**(len(p)//2)
    cap=5*n+2*n//3-1
    A,B=[list(map(int,v)) for v in subprocess.check_output(
        [sys.argv[1]],input=f"{p} {cap} 2\n",text=True).split()]
    assert len(A)==len(B)==cap+1
    return A[3*n:3*n+2*n//3],B[5*n:]

def add(out,r,v):
    if v%3:
        out[r]=(out.get(r,0)+v)%3
        if not out[r]: del out[r]

def row_back(U,V,a,b,z,x):
    # Row times [[T+ax(1+bz), bz],[axT,T]] in F3[T].
    P,Q={},{}
    for k,u in U.items():
        add(P,k+1,u)
        add(P,k,u*a*x*(1+b*z))
        add(Q,k,u*b*z)
    for k,v in V.items():
        add(P,k+1,a*x*v)
        add(Q,k+1,v)
    return P,Q

def project(w):
    p,tail=w[:-12],w[-12:]
    n=3**(len(p)//2)
    A,B=slots(p)
    x=A[0]
    history=[]
    for k in range(6):
        a,b=map(int,tail[2*k:2*k+2])
        history.append((A,B,a,b,3**k*n))
        A,B=advance(A,B,a,b)
    s=B[0]
    assert s
    # Normalize by epsilon. L/epsilon = -x A + s B + T(s A+x B).
    U,V={0:-x,1:s},{0:s,1:x}
    D={}
    for A,B,a,b,m in reversed(history):
        z=(B[0]-a)%3
        P=A[1:]
        Q=B[1:]
        W=[(v+a*x*u)%3 for u,v in zip(P,Q)]
        def sq(R): return [R[0]**2]+[-R[0]*v for v in R[1:]]
        for row,factor in [(U,1),(V,3)]:
            assert all(3**k*m*factor>=81*n for k in row)
        for ell,(c,d,l) in enumerate(zip(sq(P)+[0],sq(W)+[0],[z,*W]),1):
            r3=2*m-m//3**(ell-1)
            for k,u in U.items():
                if 3**k*m==81*n:
                    add(D,3**k*r3//3,u*(-a*b*z*c-b*d))
            for k,v in V.items():
                if 3**k*m==27*n:
                    add(D,3**k*r3,v*(-a*c+b*z*l))
        U,V=row_back(U,V,a,b,z,x)
    I={}
    for row,data in zip((U,V),short(p)):
        for k,c in row.items():
            assert k>=4
            for i,v in enumerate(data):
                if 3**k*i>=54*n: break
                add(I,3**k*i,c*v)
    L=I.copy()
    for r,v in D.items(): add(L,r,v)
    return I,D,L

def forecast(level):
    n=3**(level-6)
    for p in words(2*(level-6)+1):
        if slots(p)[1][0]!=1: continue
        for i,j in itertools.product('12',repeat=2):
            w=p+f'1{i}211{j}121222'
            if not quiet(*slots(w)): continue
            for t in (w,flip(w)):
                I,D,L=project(t)
                if min(L,default=54*n)>=27*n:
                    yield t,L

def line(w,L):
    return w+' '+(' '.join(f'{r}={L[r]}' for r in sorted(L)) or 'clear')

if __name__=='__main__':
    for w,L in sorted(forecast(int(sys.argv[2]))):
        print(line(w,L))
