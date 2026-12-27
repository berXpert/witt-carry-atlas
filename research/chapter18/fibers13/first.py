"""Independent small-precision derivation for the first non-affine union."""
from pathlib import Path
from runpy import run_path

root=Path(__file__).resolve().parents[1]
machine=run_path(str(root/"decoder/deep.py"))["machine"]
histories=run_path(str(root/"support/check.py"))["histories"]
if not __debug__:
    raise RuntimeError("enable assertions")
unit=(1,0,0,0,0,0)
[w]=[w for w,A,B in histories(5) if A==B==unit]
assert w=="21122112211"
print("unique suffix",w)


def F(p):
    return [p[i//3] if i%3==0 else 0 for i in range(10)]


def pair(P,Q,m,a):
    R=[(q+a*p)%3 for p,q in zip(P,Q)]
    if m==9:
        R[9]=(R[9]-a*P[0]**2)%3
    X=[(p+a*q+r)%3 for p,q,r in zip(F(P),P,R)]
    W=F(R)
    if m==9:
        X[9]=(X[9]+1-a*R[0]**2)%3
        W[9]=(W[9]+a)%3
    return X,W,R


def mul(p,q):
    return [sum(p[j]*q[i-j] for j in range(i+1))%3 for i in range(8)]


def power(p,n):
    out=[1]+[0]*7
    while n:
        if n%2:out=mul(p,out)
        p=mul(p,p)
        n//=2
    return out


def compare(P,Q,n):
    for m,a in ((9,1),(27,2),(81,1)):
        P,Q,R=pair(P,Q,m,a)
    e=[(p+q)%3 for p,q in zip(P,Q)]
    assert e[:2]==[0,0] and e[2]!=0
    # Compute H/t modulo t^8. 1217 is invertible modulo 54,
    # an exponent for the group of units modulo t^8.
    H=power(e[2:],pow(1217,-1,54))
    assert power(H,1217)==e[2:]
    z=(e[2]*R[0]+e[3])%3
    assert z==(2 if n==0 else 0)
    tail=[0]*10
    tail[0]=(H[0]*H[1]+z*H[0])%3
    tail[2:]=[(-x)%3 for x in power(H,407)]
    assert tail==R
    return ''.join(map(str,e)),''.join(map(str,R)),z


step,read,state=machine(54)
seen=set()
cases=set()
while state not in seen:
    n=len(seen)
    assert n<100
    seen.add(state)
    child=state
    for b in w[:5]:
        child=step(child)[int(b)]
    A=read(child)
    B=[(x-y)%3 for x,y in zip(read(step(child)[0]),A)]
    assert A[:27]==(0,)*18+(1,)+(0,)*8
    assert B[:45]==[0]*36+[2]+[0]*8
    P,Q=A[27:37],B[45:55]
    out=compare(P,Q,n)
    if (P,tuple(Q)) not in cases:
        cases.add((P,tuple(Q)))
        print(n,''.join(map(str,P)),''.join(map(str,Q)),*out)
    state=step(state)[0]
assert state==step(state)[0]
print("zero states",len(seen),"fixed",len(seen)-1)
