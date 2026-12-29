"""Exact binary trees, matrix brackets and positive word shifts."""
import sys
from itertools import product
sys.path.insert(0,'../mid41')
from interval import recursive, matrix, diff, add

zero=(0,)*4
I=(1,0,0,1)
H,K,S=(1,0,0,2),(0,2,1,0),(0,1,1,0)
basis=[H,K,S]
def times(X,Y):
    a,b,c,d=X
    e,f,g,h=Y
    return ((a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3)
def bracket(X,Y):
    return diff(times(X,Y),times(Y,X))
def span(ls):
    V={zero}
    for x in ls:
        V.update(add(v,x) for v in tuple(V))
        V.update(add(v,x) for v in tuple(V))
    return V
for D in span(basis)-{zero}:
    assert span(bracket(bracket(bracket(D,A),B),C)
                for A,B,C in product(basis,repeat=3))==span(basis)
print('nonzero directions',len(span(basis))-1)

def shattered(bits,n):
    if not bits:return set()
    if n==0:return {0}
    h=1<<(n-1)
    L=shattered(bits% (1<<h),n-1)
    R=shattered(bits>>h,n-1)
    return L|R|{h+j for j in L&R}
for bits in range(1,65536):
    assert len(shattered(bits,4))>=bin(bits).count('1')
print('trees',bits)

m=16
def mul(X,Y):
    out=[zero]*(m+1)
    for i,x in enumerate(X):
        if x==zero:continue
        for j in range(m+1-i):
            if Y[j]!=zero:out[i+j]=add(out[i+j],times(x,Y[j]))
    return out
def sandwich(X,U):
    return mul(mul(X,U),mul(X,X))
def direct(k,d,c=1):
    return recursive.pulse('HKS'[k],d,c)
def jet(w):
    return [tuple(t%3 for t in r) for r in matrix(w,m)]
starts={}
for i,j in product((1,2),repeat=2):
    w=direct(0,8,i)+direct(1,11,j)+direct(2,5)
    starts[i,j]=w
assert len(set(map(len,starts.values())))==1
blocks={ij:jet(w) for ij,w in starts.items()}
count=0
for t,a,b,c in product((2,3),range(3),range(3),range(3)):
    U,V,R,T=direct(a,t),direct(b,1),direct(b,1)*2,direct(c,1)
    vals={}
    for ij,X in blocks.items():
        W=sandwich(X,jet(U))
        W=mul(sandwich(W,jet(V)),jet(R))
        assert W[:2]==[I,zero]
        vals[ij]=sandwich(W,jet(T))
        if (a,b,c)==(1,0,2) and ij==(1,2):
            def raw(p,u):return p+p+u+p
            p=raw(starts[ij],U)
            p=R+raw(p,V)
            assert jet(raw(p,T))==vals[ij]
    for d,D,pairs in [(8,H,[((2,1),(1,1))]),(11,K,[((i,2),(i,1)) for i in (1,2)])]:
        for hi,lo in pairs:
            z=d+t+2
            assert vals[hi][:z]==vals[lo][:z]
            assert diff(vals[hi][z],vals[lo][z])==bracket(bracket(bracket(D,basis[a]),basis[b]),basis[c])
            count+=1
print('shift checks',count,'direct full products',2)
