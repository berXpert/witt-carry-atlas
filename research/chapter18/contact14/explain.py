"""Two-pair reduction on the 18, 12 and 12 leading cases."""
from scan import root
from runpy import run_path
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from fractions import Fraction
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
load = run_path(str(root/"prefix/ties.py"))["load"]


def multiply(a,b,n):
    out = [0]*n
    terms = [(i,x) for i,x in enumerate(b[:n]) if x]
    for i,x in enumerate(a[:n]):
        if x:
            for j,y in terms:
                if i+j>=n:
                    break
                out[i+j] += x*y
    return [x%3 for x in out]


def pair(A,B,m,a,b,n):
    k = n-2*m
    assert n<=6*m and len(A)>=k and len(B)>=k
    U = [(x-a*y)%3 for x,y in zip(B,multiply(A,A,k))]
    X,W = [0]*n,[0]*n
    X[::3],W[::3] = A[:(n+2)//3],U[:(n+2)//3]
    for i,(u,v) in enumerate(zip(multiply(X,A,k),multiply(U,U,k)),2*m):
        X[i] = (X[i]+a*u-b*v)%3
    if n>4*m:
        fifth = multiply(multiply(X[:2*m],A,n-4*m),A,n-4*m)
        fourth = multiply(W[:2*m],U,n-4*m)
        for i in range(n-4*m):
            X[4*m+i] = (X[4*m+i]+fifth[i])%3
            W[4*m+i] = (W[4*m+i]+b*fourth[i])%3
    return X,W


def graph(A,B,m,r):
    x,s = A[0],B[0]
    return (-s*A[m+r]+x*B[m+r]+
            (x*A[m+r//3]+s*B[m+r//3] if r%3==0 else 0))%3


def seed(w,k,n):
    _,(a,b) = next(load(sys.argv[1],{w:4*k+n-1}))
    assert not any(a[:2*k]) and not any(b[:4*k])
    return a[2*k:2*k+n],b[4*k:]


def run(row):
    w,s,r,h = row
    k = 3**((len(w)-5)//2)
    sign = -int(s)%3
    assert tuple(sign*int(v)%3 for v in w[-4:])==(1,2,2,2)
    A,B = seed(w[:-4],k,2*k)
    A,B = [sign*z%3 for z in A],[sign*z%3 for z in B]
    x = A[0]
    assert x and B[0]==2
    R,S = [x*v%3 for v in A],[-v%3 for v in B]
    R[0]=S[0]=0
    assert not any(R[:2*k//3]) and not any(S[:2*k//3])
    Q = [(-u+v+z)%3 for u,v,z in zip(multiply(R,R,2*k),
                                      multiply(R,S,2*k),multiply(S,S,2*k))]
    P,T = pair(A,B,k,1,2,4*k)
    X,W = pair(P,T,3*k,2,2,10*k)
    assert T[0]==1 and W[0]==2 and X[0]==x
    first = next((j for j in range(1-3*k,0) if graph(P,T,3*k,j)),None)
    assert all(graph(X,W,9*k,j)==0 for j in range(1-9*k,0))
    values = []
    for j in range(k):
        v = x*(S[k+j]+Q[k+j])
        if j%3==0:
            v -= R[k+j//3]
        if j%27==0:
            v += R[k+j//27]+S[k+j//27]
        assert v%3==graph(X,W,9*k,j)
        values.append(v%3)
    assert next(i for i,v in enumerate(values) if v)==int(r)
    assert values[int(r)]==int(h)
    if k==729:
        t = ''.join(str(sign*int(d)%3) for d in w)
        i,j = int(t[6]),int(t[10])
        a,b = seed(w[:9],81,217)
        U = [(sign*p-q)%3 for p,q in zip(b,multiply(a,a,127))]
        assert [(n,u) for n,u in enumerate(U[:73]) if u]==[(54,1),(72,2)]
        square = multiply(U,U,127)
        assert square[108]==square[126]==1
        # Rebuild the necessary slots from nine units, using only degree 540.
        a,b = [sign*v%3 for v in a],[sign*v%3 for v in b]
        p,q = pair(a,b,81,1,j,379)
        assert p[0]==2 and not any(p[1:162]) and not any(q[:162])
        g,d = pair(p,q,243,1,2,865)
        assert g == A[:865] and d == B[:865]
        V = [(y-z)%3 for y,z in zip(q,multiply(p,p,379))]
        V3 = [0]*1135
        V3[::3] = V
        for l,v in enumerate(multiply(V3,V,163),972):
            V3[l] = (V3[l]-v)%3
        assert V3==B[:1135]
        if t.startswith('11'):
            assert values[243]==values[405]==(1+i-j)%3
        else:
            assert values[243]==values[405]==-j%3
    if k==2187:
        assert first==-729
    return w,first,[-x*v%3 for v in values]


def main():
    rows = []
    for lev,threshold in [(8,243),(9,1377),(10,4131)]:
        for line in (root/f"contact{lev+4}/expected.txt").read_text().splitlines():
            p = line.split()
            if p[0].isdigit() and len(p[0])==2*lev+1 and int(p[2])>=threshold:
                rows.append(p[:4])
    assert len(rows)==42
    old = []
    counts = Counter()
    with ThreadPoolExecutor(4) as pool:
        for w,first,v in pool.map(run,rows):
            m = 3**(len(w)//2)
            r = next(i for i,x in enumerate(v) if x)
            d = 378*m
            j = 9*m+r
            if len(w)==17 and r==459:
                assert v[459]==1 and not any(v[460:485]) and v[485]==2
                old.append(v)
            if len(w)==19:
                differences = {next(i for i,x in enumerate(v)
                    if x!=(u[i//3] if i%3==0 else 0)) for u in old}
                assert len(old)==4 and len(differences)==1
                delta = differences.pop()
                counts[delta]+=1
            else:
                delta = '-'
            print(w,first,r,v[r],delta,j,Fraction(j,d),flush=True)
    print('first differences',sorted(counts.items()))


if __name__=='__main__':
    main()
