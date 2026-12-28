from collections import defaultdict
from itertools import product
from functools import lru_cache
import sys
sys.path.insert(0,'../contact40')
from sweep import step,bound
sys.path.insert(0,"../contact38")
from abstract import law

step=lru_cache(maxsize=100000)(step)


@lru_cache(None)
def stable(R):
    shifts=[(j,bound(j)) for j,c in enumerate(R) if c]
    return [min(j+i*b for j,b in shifts) for i in range(32)]


def match(k,H,R,G,S,L,n):
    d=2268+k
    stack=[(1,H,R,())]
    m=stable(R)
    while stack:
        i,X,Y,path=stack.pop()
        cap=min(m[i],n)
        if Y[:cap]!=S[:cap]:continue
        if cap==n:return path
        if (d+i)%3 and i<L:
            assert i<len(X)
            choices=[(G[i]-X[i])*d*X[0]%3]
        else:choices=range(3)
        for a in choices:
            stack.append((i+1,step(X,d,i,a),step(Y,1620,i,a,False),path+(a,)))


@lru_cache(None)
def answers(b,a,c,p,q):
    i=(a+p-b)%3
    return tuple(law(b,a,c,p,q,i,j) for j in (1,2))


def read():
    D=defaultdict(dict)
    outputs=defaultdict(set)
    with open(sys.argv[1],'rb') as f:
        for z in range(320):
            for u in product((1,2),repeat=5):
                for digits in product((1,2),repeat=5):
                    b,a,c,p,q=digits
                    if (b-a-p)%3==0:continue
                    x,s,k,h,t=f.read(5)
                    assert x==3-b and s==(b-a-p)%3
                    k+=100
                    if k not in {152,155,188,190,191,196}:
                        outputs[x,s,(k,h) if k<197 else None].add(answers(*digits))
                        continue
                    H=bytes(c if (i+k)%3 else 0 for i,c in enumerate(f.read(30)))
                    R=f.read(324-k)
                    assert stable(R)[1]>=81
                    D[x,s,k,h,R[:81]].setdefault((H,R,t),'0'*z+''.join(map(str,u))+'0'+''.join(map(str,digits)))
        assert not f.read()
    assert all(len(v)==1 for v in outputs.values())
    print("nonbranching keys",len(outputs))
    return D


def candidates(D):
    for key,table in D.items():
        k=key[2]
        for (H,R,t),w in table.items():
            for (G,S,v),z in table.items():
                if t>=v:continue
                r=next((i for i in range(len(R)) if i%3 and (R[i] or S[i])),0)
                lim=r if R[r]!=S[r] else len(R)
                yield lim,k,H,R,G,S,w,z


if __name__=='__main__':
    pairs=list(candidates(read()))
    print("prefix comparisons",len(pairs))
    counts=defaultdict(int)
    for lim,k,H,R,G,S,w,z in pairs:
        L=min(7,197-k)
        n=min(122,312-k)
        if lim<n:continue
        counts[k]+=1
        assert match(k,H,R,G,S,L,n) is None,(w,z)
    print("tangent searches",sorted(counts.items()))
