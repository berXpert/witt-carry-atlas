"""Refine only the four uncovered unlabeled orbits, allowing reversal."""
from cover import canonical,reverse,sys
import compare as c
from itertools import combinations

def sign(X):
    return {i:v*(-1)**(i%2)%3 for i,v in X.items()}

def match(w,z,N):
    k,X,Y=w
    _,G,S=z
    assert k==14086 and X[0]==G[0]
    d=52488+k
    c.lenlimit={c.base:N,d:700}
    Y={j:v for j,v in Y.items() if j<N}
    pivots=[(j,c.stride(c.base+j)) for j in Y]
    stack=[(1,X,Y)]
    best=-1
    while stack:
        i,H,Q=stack.pop()
        m=min(N,min(j+b*i for j,b in pivots))
        mismatch=min((j for j in Q.keys()|S.keys() if j<m and Q.get(j)!=S.get(j)),default=m)
        if mismatch<m:
            best=max(best,mismatch)
            continue
        if m==N:return N
        assert i<700
        options=range(3) if (d+i)%3==0 else [(G.get(i,0)-H.get(i,0))*d*H[0]%3]
        for a in options:
            stack.append((i+1,c.step(H,d,i,a,True),c.step(Q,c.base,i,a,False)))
    return best


groups={}
for path in sys.argv[1:]:
    for w,(k,H,Q) in c.inputs(path):
        assert k==14086
        u=canonical(k,H,Q)
        groups.setdefault(min(u,reverse(u)),{})[w]=(k,H,Q)

assert len(groups)==4 and all(len(g)==4 for g in groups.values())
for idx,(key,G) in enumerate(sorted(groups.items())):
    for (w,X),(z,Y) in combinations(sorted(G.items()),2):
        if w[-13]==z[-13]:continue
        lengths=[]
        for target in [Y,(Y[0],sign(Y[1]),sign(Y[2]))]:
            for N in [11550,11650,11900,26244-k]:
                n=match(X,target,N)
                if n<N:break
            lengths.append(n)
        m=max(lengths)
        assert match(X,Y,m)==m and m==11535
        print(idx,w,z,*lengths,k+m,flush=True)
