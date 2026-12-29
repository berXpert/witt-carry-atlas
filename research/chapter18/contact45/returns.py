"""Forward and backward counts on reduced rational states over F3."""
from collections import Counter

def silent(s):
    return ((-s%3,1),(1,s))


def trim(X):
    while len(X)>1 and X[-1]==0:X.pop()
    return tuple(X)


def reduce_pair(A,B,p):
    if all(sum(x*(-p)**(i%2) for i,x in enumerate(f))%3==0 for f in (A,B)):
        for f in (A,B):
            for i in range(1,len(f)):f[i]=(f[i]-p*f[i-1])%3
            assert f[-1]==0
    return trim(A),trim(B)


def edges(state,inverse):
    N,D=state
    n=max(len(N),len(D))+1
    N=N+(0,)*(n-len(N))
    D=D+(0,)*(n-len(D))
    for p in (1,-1):
        if not inverse:
            A=[(x+p*y)%3 for x,y in zip(N,D)]
        for q in (1,-1):
            if inverse:
                B=[(D[i]+q*N[0]*N[i-1])%3 for i in range(n)]
                A=[(N[i]+p*(N[i-1]-B[i]))%3 for i in range(n)]
            else:
                B=[(D[i]+p*D[i-1]-q*A[0]*A[i-1])%3 for i in range(n)]
            yield reduce_pair(A.copy(),B,p)


def step(table,inverse):
    out=Counter()
    for state,count in table.items():
        for child in edges(state,inverse):
            out[child]+=count
    assert sum(out.values())==4*sum(table.values())
    return out


def dot(a,b):
    return sum(c*b[t] for t,c in a.items())


def product(a,b):
    return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def main(m):
    # A_n and F_n represented by the two entries of their positive row.
    T=Counter({silent(1):1})
    U=[Counter({silent(s):1}) for s in (1,2)]
    A=[(1,0)]
    F=[(0,0)]
    for i in range(1,m+1):
        if i%2:T=step(T,False)
        else:U=[step(u,True) for u in U]
        a=tuple(dot(T,u) for u in U)
        A.append(a)
        via=[product(F[j],A[i-j]) for j in range(1,i)]
        f=tuple(a[k]-sum(v[k] for v in via) for k in (0,1))
        assert min(f)>=0
        F.append(f)
        print(i,*a,*f,len(T),len(U[0]),flush=True)
    for line in open('../contact44/returns.txt'):
        i,u,_,v,_=line.split()
        assert F[int(i)]==(int(u),int(v))

if __name__=='__main__':main(20)
