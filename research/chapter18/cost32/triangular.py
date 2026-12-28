"""Formal sparse arrays only. No claim these jets arise from words."""
from forms import descend
step=descend.__globals__['step']

def test(x,l,d):
    n=len(x)
    A=(l,)+(0,)*n
    B=(0,*x)
    g=2
    path=[]
    for i in range(d):
        s=(-1)**(d-i)
        path.append((tuple(s*v%3 for v in A),tuple(s*v%3 for v in B),s*g%3,s%3))
        a,b=step(A,B,g,1)
        A=tuple(-v%3 for v in a[:n+1])
        B=tuple(-v%3 for v in b[:n+1])
        g=1
    l=A[0]
    assert B[0]==(g+1)%3
    L=[1]+[(y+g*l*t)%3 for t,y in zip(A[1:],B[1:])]
    a=[A[1]+g-1]+[A[i+1]+g*l*A[i]+L[i] for i in range(1,n)]
    v=L[1:]
    h=[a[0]]+[a[i]+v[i-1]+l*a[i-1] for i in range(1,n)]
    b=[v[i]-l*a[i] for i in range(n)]
    f=[h[0]]+[h[i]+b[i-1]-l*h[i-1] for i in range(1,n)]
    z=[b[i]+l*(h[i]+f[i]) for i in range(n)]
    T=[l*(z[i+2]-f[i+1]-l*z[i+1])-f[i] for i in range(n-2)]
    J=[-l*(T[i+1]+b[i]) for i in range(n-3)]
    D=[-l*(J[i+1]+v[i]) for i in range(n-4)]
    ans=[z[0]-l,z[1]-f[0]+1,T[0]+1,J[0]-1,D[0]+1]
    C=[g*l*(-D[i]-B[i]-(g-1)*l*A[i]) for i in range(1,n-4)]
    for j,(P,Q,p,q) in enumerate(reversed(path)):
        assert q*(Q[0]-p)%3==1
        ans.append(C[0]-(-1)**j)
        C=[p*l*(-c+(-1)**j*(-l*P[i]+q*(Q[i]+p*l*P[i])))
           for i,c in enumerate(C[1:],1)]
    return [v%3 for v in ans+C]

def solve(l,d,r):
    n=5+d+r+1
    zero=[0]*n
    base=test(zero,l,d)
    x=zero.copy()
    for i in range(n):
        unit=zero.copy()
        unit[i]=1
        v=test(unit,l,d)
        assert v[:i]==base[:i]
        pivot=(v[i]-base[i])%3
        assert pivot
        x[i]=pivot*(int(i==n-1)-test(x,l,d)[i])%3
    assert test(x,l,d)==[0]*(n-1)+[1]
    return ''.join(map(str,x))

for l in (1,2):
    for d in (0,1,3,12,24):
        print(l,d,solve(l,d,12))
