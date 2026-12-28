"""Exact interval images of complementary positive rotations."""
from pathlib import Path
from random import Random
import sys
sys.path[:0]=['../mid39','../mid38']
import recursive
from check import matrix
from construct import expand,action,old,walk,seeds,prefix_table,primitives
loops={}
for line in Path('../mid40/loops.txt').read_text().splitlines():
    a,b,c,t,n,w=line.split()
    loops[int(a),int(b),int(c),int(t)]=w

def cores(r):
    t=3**r
    negplus=loops[2,1,2,1]*t
    return negplus+loops[2,2,1,1]*t,negplus+loops[1,1,2,1]*t

def apply(M,X):
    A,B=X
    P,Q=[0]*len(A),[0]*len(B)
    for s,(a,b,c,d) in enumerate(M):
        if a or b or c or d:
            for j in range(len(A)-s):
                P[s+j]+=a*A[j]+b*B[j]
                Q[s+j]+=c*A[j]+d*B[j]
    return tuple(x%3 for x in P),tuple(x%3 for x in Q)

def diff(A,B):
    return tuple((x-y)%3 for x,y in zip(A,B))

def add(A,B):
    return tuple((x+y)%3 for x,y in zip(A,B))

def run(data,r,b,w):
    N=3**(r+1)
    k=(N-1)//2
    d=(3**b+1)//4
    i=k+d
    n=3**(2*w)
    start=i+n//3+1
    m=start+w-1
    assert m<2*k and m-i<d
    U,K=cores(r)
    V=primitives['S',1]
    W=recursive.pulse('S',d)
    X,Y=matrix(W+U,i),matrix(U+W,i)
    assert X[:i]==Y[:i] and diff(X[i],Y[i])==(0,2,1,0)
    def raw(h):
        return V*(N-h)+U*2+V*h+W+V*(N-h)+U+V*h
    matrices=[matrix(raw(h),m) for h in range(n)]
    for h in range(n):
        for j in range(h):
            q=h-j
            z=1
            while q%3==0:q//=3;z*=3
            assert matrices[h][:i+z]==matrices[j][:i+z]
            assert diff(matrices[h][i+z],matrices[j][i+z])==((-q)%3,0,0,q%3)
    cost=2*len(raw(0))
    print('width',m,'anchor',i,'weight',b+1,'slots',start,m,'joint pairs',cost)
    independent=[]
    for s in range(start,m+1):
        # Two binary alternatives per direction on the same prescribed slots.
        T=recursive.pulse('S',s-k)
        independent.append(2*(len(U)+len(K)+2*len(T)))
    print('separate pairs',*independent,'total',sum(independent))
    def project(X):
        return X[0][start:]+X[1][start:]
    for l in (1,2):
        rng=Random(4100+l)
        u=(1,2) if l==1 else (2,0)
        v=(1,0) if l==1 else (0,0)
        prefix=prefix_table(data,l)[0,v,u]
        for test in range(32):
            letters=''.join(rng.choice('HKS') for _ in range(6))
            pre=prefix+expand(l,0,''.join(primitives[c,1] for c in letters))
            J,mid=old['from_seed'](l,m,pre)
            assert mid==v and J[1][0]==0
            points=[project(apply(M,J)) for M in matrices]
            if len(set(points))>n//2:break
        assert len(set(points))>n//2
        # Since A_h-I starts in degree d and A_h-A_0 at i+1,
        # A_h A_j agrees with A_h+A_j-I up to a fixed correction.
        base=project(apply(matrices[0],apply(matrices[0],J)))
        deltas=[diff(p,points[0]) for p in points]
        solutions={}
        for h,p in enumerate(deltas):
            for j,q in enumerate(deltas):
                solutions.setdefault(add(base,add(p,q)),(h,j))
        assert len(solutions)==n
        for target,(h,j) in solutions.items():
            assert project(apply(matrices[j],apply(matrices[h],J)))==target
        target=tuple((a+l)%3 for a in range(2*w))
        h,j=solutions[target]
        word=pre+expand(l,0,raw(h)+raw(j))
        Z,M0=old['from_seed'](l,m,pre[:2])
        assert action(l,Z[1][0],M0,data[l,pre[:2]],word[2:])==(0,v,u)
        assert project(apply(matrix(raw(h)+raw(j),m),J))==target
        if w==1:assert project(old['from_seed'](l,m,word)[0])==target
        print('sign',l,'prefix',letters,'single image',len(set(points)),
              'sum image',len(solutions),'target',''.join(map(str,target)),
              'parameters',h,j,'length',len(word))

if __name__=='__main__':
    data=seeds()
    for args in [(3,3,1),(5,5,2)]:run(data,*args)
