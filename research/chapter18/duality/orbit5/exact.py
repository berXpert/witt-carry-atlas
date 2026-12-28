from collections import Counter, defaultdict
from prefix import np, table, norm, head


def reduce(v,i,j):
    n=len(v)
    t=table(i,j,n)
    # Close the sparse support under all stabilizer generators.
    support=set(map(int,np.flatnonzero(v)))
    edges=defaultdict(list)
    for k in range(n):
        if k not in support:
            continue
        for l in np.flatnonzero(t[k,1:n-k])+1:
            for d in range((-i)%3,(n-1-k)//l+1,3):
                r=k+int(l)*d
                if (j+r)%3:
                    support.add(r)
                    edges[d].append((r,k,t[k,l]))
    slots=sorted(support)
    idx={k:b for b,k in enumerate(slots)}
    a=v[slots].copy().astype(np.int32)
    gens={}
    for d,es in edges.items():
        g=np.eye(len(a),dtype=np.int32)
        for r,k,c in es:
            g[idx[r],idx[k]]=c
        gens[d]=g
    # D4 elimination on the invariant subspace spanned by these slots.
    pivots=[]
    for k in range(len(a)):
        move={d:int((g[k]@a-a[k])%3) for d,g in gens.items()}
        active=[d for d,b in move.items() if b]
        if active:
            d=max(active)
            pivots.append(slots[k])
            p=gens.pop(d)
            for _ in range(-int(a[k])*move[d]%3):
                a=p@a%3
            assert not a[k]
            for e in active:
                if d!=e:
                    for _ in range(-move[e]*move[d]%3):
                        gens[e]=p@gens[e]%3
    out=np.zeros_like(v)
    out[slots]=a
    return out,pivots


def last(data,m,todo):
    for extra in (0,45):
        if not todo: break
        out={}
        for w in sorted({q for w,z,_ in todo for q in (w,z)}):
            e,h=data[w][4:]
            a=head(e)[0]
            cap={7046:1380,8074:1170}[a]+extra
            v,r,i,j=norm(e,h,m,cap)
            b,p=reduce(v,i,j)
            out[w]=(b,r)
        left=[]
        hist=Counter()
        for w,z,eps in todo:
            a,r=out[w]
            b,t=out[z]
            assert r==t and r%2==0
            c=b.copy()
            c[1::2]*=eps
            hit=head((a-c)%3)
            if hit:
                hist[eps,r+hit[0]]+=1
            else:
                left.append((w,z,eps))
        print('extra',extra,sorted(hist.items()),len(left))
        todo=left
    return todo
