"""Common rational eigenlines on surviving words over F3[x]."""
from collections import Counter

def trim(a):
    while a and not a[-1]:a.pop()
    return tuple(a)
def add(a,b,c=1):
    return trim([((a[i] if i<len(a) else 0)+(c*b[i] if i<len(b) else 0))%3 for i in range(max(len(a),len(b)))])
def step(A,B,P,e):
    V=add(B,A,P)
    U=add(A,(0,)+A,P)
    if e:U=add(U,(0,)+V)
    return U,V

def scan(depth):
    rows=Counter()
    one=(1,)
    def visit(n,z,a,b,c,d,det):
        if n==depth:return
        for p in (1,2):
            v=(z-p)%3
            A,C=step(a,c,p,v)
            B,D=step(b,d,p,v)
            delta=add(det,(0,)+det,p)
            if not v:
                rows[n+1]+=1
                assert len(A)==n+2 and len(C)==n+1
                assert add(A,D)!=add(one,delta)
            visit(n+1,v,A,B,C,D,delta)
    visit(0,0,one,(),(),one,one)
    print('nonsplit',sum(rows.values()),'through',depth)
if __name__=='__main__':scan(16)
