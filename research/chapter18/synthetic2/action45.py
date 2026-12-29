"""Compare probes on legal label strings. Run in synthetic2."""
from pathlib import Path
exec(Path('language42.py').read_text().split('a=classify(map')[0])

def advance(a,z,p):
    w=(z-p)%3
    e=int(bool(w))
    u=[(x,(y+p*x)%3) for x,y in a]
    return tuple(((x+h)%3,y) for (x,y),h in zip(u, [p-e*w]+[p*b+e*c for b,c in u])),w

def recover(a,w,j):
    # Fill omitted top X from Y at one lower degree.
    a=list(a)+[((1+bool(w))*a[-1][1]%3,0)]
    out=[]
    for d in range(j+1,1,-1):
        x,y=a[d-1]
        assert x and not y
        if d==2:
            p=a[0][1]
        else:
            t=(a[d-3][1]*x-a[d-2][1]*a[d-2][0])%3
            p=t or (-w)%3
        assert p
        out.append(p)
        b=[]
        for i,(x,y) in enumerate(a):
            h=p-w if not i else p*b[-1][0]+bool(w)*a[i-1][1]
            b.append(((x-h)%3,(y-p*(x-h))%3))
        assert b.pop()==(0,0)
        a,w=b,(w+p)%3
    assert a==[(1,0)]
    return tuple(reversed(out))

def words(mask,j):
    if not j:yield ()
    else:
        for p in units:
            m=masks[edges[masks.index(mask)][p-1]]
            if m:
                for s in words(m,j-1):yield s+(p,)

def width(vals,j):
    for m in range(1,j+2):
        if len({tuple(a[:m] for a in bundle) for bundle in vals})==len(vals):return m
    return 0
for j in range(1,15):
    opt=[1,1,1]
    total=0
    for t in range(0,48,4):
        w=states[t][0]
        samples=[]
        for s in words(1<<t,j):
            probes=[]
            for seed in [(0,0),(1,0),(0,1)]:
                a=(seed,)+((0,0),)*j
                z=(w+sum(s))%3
                for p in s:a,z=advance(a,z,p)
                assert z==w
                probes.append(a)
            assert recover(probes[1][:j],w,j)==s
            samples.append(probes)
        total+=len(samples)
        for i,group in enumerate([(0,),(1,),(0,1,2)]):
            m=width([tuple(row[k] for k in group) for row in samples],j)
            opt[i]=max(m,opt[i]) if m and opt[i] else 0
    print(j,total,*opt,flush=True)
