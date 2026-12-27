"""Exhaust all five-slot inputs consistent with the first five silence equations."""
from predict import advance,row_back,slots,flip
from itertools import product
from collections import Counter

def run(A,B,word,scale,U,V):
    x=A[0]
    steps=[]
    m=1
    for a,b in zip(map(int,word[::2]),map(int,word[1::2])):
        steps.append((A,B,a,b,m))
        A,B=advance(A,B,a,b)
        m*=3
    out=[0]*5
    injection={}
    for P,Q,a,b,m in reversed(steps):
        z=(Q[0]-a)%3
        P=P[1:6]
        W=[(v+a*x*u)%3 for u,v in zip(P,Q[1:6])]
        def sq(R):return [R[0]**2]+[-R[0]*k for k in R[1:]]
        for k,u in U.items():
            r=3**k*m
            injection[r]=(injection.get(r,0)+u*(a-b*z*z))%3
            assert r>=scale
            if r==scale:
                for j,(c,d) in enumerate(zip(sq(P),sq(W))):out[j]+=u*(-a*b*z*c-b*d)
        for k,v in V.items():
            assert 3**k*m*3>=scale
            if 3**k*m*3==scale:
                for j,(c,h) in enumerate(zip(sq(P),[z,*W])):out[j]+=v*(-a*c+b*z*h)
        U,V=row_back(U,V,a,b,z,x)
    return [i%3 for i in out],A[:6],B[:6],U,V,{k:v for k,v in injection.items() if v}

def verify(A,B):
    x=A[0]
    K=({1:1,2:-x,3:1},{0:1,3:x})
    C=({0:-x,1:2},{0:2,1:x})
    block,R,S,U,V,J=run(A,B,'2211',9,*K)
    assert U=={3:1,4:3-x,5:1} and V=={2:1,5:x} and J=={}
    assert R[0]==x and S[0]==1
    def suffix(P,Q):
        d,_,q,u,v,j=run(P,Q,'112112121222',81,*C)
        assert q[0]==2 and u=={5:1,6:3-x,7:1} and v=={4:1,7:x}
        assert j=={81:2,243:x,729:1}
        return d
    old,new=suffix(A,B),suffix(R,S)
    return tuple((i+j-k)%3 for i,j,k in zip(block,new,old))

def exhaustive():
    counts=Counter()
    for x in (1,2):
        for terms in product(range(3),repeat=5):
            # Solve A_i + x B_i - x A_(i-1) + A_(i-2) + B_(i-3) = target_i
            # in tail indices 1..5. Tail slots at nonpositive indices vanish.
            a=[0]+list(terms)
            b=[0]
            for i,h in enumerate([1,-x,1,0,0],1):
                b.append(x*(h-a[i]+x*a[i-1]-(a[i-2] if i>=3 else 0)
                         -(b[i-3] if i>=4 else 0))%3)
            counts[verify([x]+a[1:],[1]+b[1:])]+=1
    assert counts=={(0,0,0,0,2):486}
    return counts

if __name__=='__main__':
    print(exhaustive())
