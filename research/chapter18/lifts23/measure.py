"""Cylinders of parent jets with free final trits at each width."""
from data import f,cube
step=f["step"]


def sat(rows,e):
    w=len(e)
    q=(w+2)//3
    h=max(3,1+(w-19)//9)
    t=min(q,h+2)
    projected=set()
    matched=set()
    for e0,y in rows:
        assert e0[18] and all(i in (0,18,27,36,45,54) or (i>=60 and i%3==0) for i,a in enumerate(e0) if a)
        assert y[83]
        choices={(e0[:w],y[:81+t])}
        for j in range(h):
            cands=set()
            for a,b in choices:
                for _ in range(2 if j==0 else 3):
                    cands.add((a,b))
                    a,b=step(a,1215,j),step(b,324,j)
            limit=min(w,18+9*(j+1))
            choices={(a,b) for a,b in cands if a[:limit]==e[:limit]}
        for a,b in choices:
            assert a==e
            assert q==t or b[83]
            matched.add(e0)
            projected.add(b[81:])
    assert matched=={a for a,b in rows}
    return projected


def first(d):
    return next((i for i,v in enumerate(d) if v),len(d))


def dr(points):
    return {bytes((a-b)%3 for a,b in zip(y,x)) for y in points for x in points}


def more(rows,e):
    q=(len(e)+2)//3
    queue=[(a[:len(e)],y[:81+q]) for a,y in rows]
    seen=set(queue)
    for a,y in queue:
        for j in range(q):
            p=step(a,1215,j),step(y,324,j)
            if p not in seen:
                queue.append(p)
                seen.add(p)
    return {y[81:] for a,y in queue if a==e}


def cutoff(indices):
    return max((3*i+1 for i in indices),default=0)


def stats(P,q,u):
    from collections import Counter
    t=len(next(iter(P)))
    assert all(len(p)==t for p in P) and 3*t>=q
    D=dr(P)
    # Count nonzero source differences by first index.
    counts=Counter(first(p) for p in D if any(p))
    for i in counts:counts[i]*=3**(q-t)
    for i in range(t,q):counts[i]=2*3**(q-i-1)
    assert 1+sum(counts.values())==len(D)*3**(q-t)
    # F(D) in pooled actual images iff D=u*cube(other difference).
    possible={bytes(u*a%3 for a in cube(p,q)) for p in D}
    accepted={a for a in possible if a[:t] in D}
    accepted_counts=Counter(first(p) for p in accepted if any(p))
    rejected=counts-accepted_counts
    equal=(u==1 and bytes([1])+bytes(t-1) in D)
    disagreement=counts.copy()
    if equal:
        disagreement[0]-=2
        if not disagreement[0]:del disagreement[0]
    actual=cutoff(i for i in counts if 3*i<q)
    return (len(P)*3**(q-t),1+sum(counts.values()),len(possible),len(accepted),
            cutoff(counts),actual,cutoff(disagreement),cutoff(rejected))
