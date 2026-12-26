"""All pivot-retaining tradeoffs by enumerating achievable derivative spans."""
from witness import profiles,packed,dist
from math import prod
import sys

def basis(seq):
    p={}
    for x in seq:
        while x:
            j=x.bit_length()
            if j not in p:
                p[j]=x
                break
            x^=p[j]
    for i in sorted(p):
        for j in p:
            if j>i and (p[j]>>(i-1))&1:p[j]^=p[i]
    return tuple(sorted(p.values()))

def run(m):
    s=(m+1)//2
    M=packed(m-1)
    n=2**(m-1-s)
    def subrows(c):
        for j in range(0,len(c),n):
            yield sum((v^c[j])<<i for i,v in enumerate(c[j:j+n]))
    groups={}
    for d,c in enumerate(zip(*M)):
        G=basis(subrows(c))
        if G:groups.setdefault(G,[]).append(d)
    spaces={()}
    for G in groups:
        spaces |= {basis(V+G) for V in spaces}
        assert len(spaces)<50000
    print('bits, distinct nonzero degree spans, reachable spaces',m,len(groups),len(spaces),flush=True)
    W=packed(m)
    C={i:sum(v<<k for k,v in enumerate(c)) for i,c in enumerate(zip(*W)) if min(c)!=max(c)}
    P={2**(m+1)-2**i-(m+1-i) for i in range(1,m+1)}
    R,S,costs=profiles(m,C,P)
    assert all(S[j]>=2**j for j in range(s)) and all(R[j]>=2**(m-j) for j in range(s,m+1))
    assert S[s:]==[2**(m-1-j)+1 for j in range(s,m)]+[1]
    assert R[:s]==[2**j for j in range(s)]
    assert all(d in C for G in groups for d in groups[G])
    pools=[]
    for V in sorted(spaces):
        excluded={d for G in groups if basis(G+V)!=V for d in groups[G]}
        U=set(C)-excluded
        assert P<=U
        # Compute all later ranks by restricting the derivative subspace.
        ranks=[]
        for j in range(s,m):
            b=2**(m-1-j)
            rows=[x>>k & ((1<<b)-1) for x in V for k in range(0,n,b)]
            ranks.append(b+len(basis(rows+[(1<<b)-1])))
        cost=prod(R[:s]+ranks)
        if m<=7:assert min(profiles(m,C,U)[2])==cost
        pools.append((cost,len(U),U))
    # A superset at equal or lower cost dominates both objectives.
    candidates=[(c,k,U) for c,k,U in pools if not any(d<=c and U<T for d,_,T in pools)]
    print('undominated by inclusion',len(candidates),flush=True)
    # Pack each transcript once. Restrict by masking the excluded degrees.
    T=[int.from_bytes(bytes(sum(v<<k for k,v in enumerate(w[i:i+8])) for i in range(0,len(w),8)),'little') for w in W]
    def protection(U):
        mask=sum(1<<d for d in U)
        e=min(((x^y)&mask).bit_count() for i,x in enumerate(T) for y in T[:i])-1
        if m<=7:assert e==dist(m,C,U)[0]-1
        return e
    best=(0,0)
    previous=set()
    step=0
    for c in sorted({c for c,k,U in candidates}):
        trial=[(k,protection(U),U) for cost,k,U in candidates if cost==c]
        values=[(k,e) for k,e,U in trial]
        now=(max(best[0],max(k for k,e in values)),max(best[1],max(e for k,e in values)))
        if now!=best:
            winner=next(U for k,e,U in trial if (k,e)==now)
            lower=prod(R[:s])*prod(2**(m-1-s-j)+1+(step>>j) for j in range(m-s))
            assert c==lower
            print('product, max readings, max erasures, nested',c,*now,previous<=winner,flush=True)
            print('excluded',*sorted(set(C)-winner),flush=True)
            previous=winner
            step+=1
        best=now
    assert step==n
if __name__=='__main__':
    for m in range(4,1+int(sys.argv[1])):run(m)
