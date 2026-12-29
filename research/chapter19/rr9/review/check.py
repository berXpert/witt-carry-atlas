"""RR9. Evaluate coordinate monomials directly on a Newton sampling set."""
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')

ROWS = Path(__file__).resolve().parents[2]/'rr8/image/rows.txt'
LIMIT = 6


def pack(it):
    a=b=0
    for i,v in enumerate(it):
        if v==1:
            a |= 1<<i
        if v==2:
            b |= 1<<i
    return a,b


def multiply(v,w):
    a,b=v
    c,d=w
    return (a&c)|(b&d),(a&d)|(b&c)


def insert(basis,v):
    a,b=v
    while a|b:
        bit=(a|b)&-(a|b)
        if bit not in basis:
            basis[bit]=(a,b) if a&bit else (b,a)
            return True
        c,d=basis[bit]
        if b&bit:
            c,d=d,c
        z=~(a|b)
        y=~(c|d)
        a,b=(a&y)|(z&d)|(b&c),(b&y)|(z&c)|(a&d)
    return False


def direct(Y):
    if not Y:
        return [0]*(LIMIT+1)
    basis={}
    unit=((1<<len(Y))-1,0)
    insert(basis,unit)
    factors = [pack(col) for col in zip(*Y)]
    frontier = [((),unit)]
    ranks=[1]
    for d in range(1,LIMIT+1):
        nxt=[]
        for m,v in frontier:
            for j in range(m[-1] if m else 0,30):
                if m[-2:]==(j,j):
                    continue
                w=multiply(v,factors[j])
                if insert(basis,w):
                    nxt.append((m+(j,),w))
        frontier=nxt
        ranks.append(len(basis))
    assert len(basis)*len(Y)<=50_000_000
    return ranks


def series(bits):
    coeff=[1]
    for n in [2]*bits+[3]*8:
        coeff=[sum(coeff[max(0,j-n+1):j+1]) for j in range(len(coeff)+n-1)]
    return [sum(coeff[:j+1]) for j in range(len(coeff))]


def key(p,x):
    D=(p[5]-p[22])%3
    assert D
    return (() if x else (p[0]-1,))+(D-1,)+p[22:]


def grid_point(x,D,V):
    # V lists offsets 6 through 27. Reconstruct all thirty coordinates.
    v=(0,-x)+V
    u=[-a for a in v]
    u[0]=v[2]+D
    u[3]+=x
    u[6]-=v[2]
    u[9]-=v[3]+x
    return tuple(a%3 for a in (x,-x,x,0,0,*u,x,0,x,0,0,*v))


def run(label,sector):
    R = [p for p,h in sector if h!=32808]
    G = {p for p,h in sector if h==32808}
    signs = sorted({p[0] for p in G})
    fixed = len(signs)==1
    grid = series(1 if fixed else 2) if G else [0]*19
    assert grid[-1]==len(G)
    sample=[]
    for x,D in product(signs,(1,2)):
        for V in product(range(3),repeat=8):
            p=grid_point(x,D,V)
            assert p in G
            c=key(p,fixed)
            if sum(c)<=LIMIT:
                sample.append((sum(c),c,p))
    assert len(sample)==grid[LIMIT]
    rank=direct([p for d,c,p in sorted(sample)]+R)
    extra=[y-z for y,z in zip(rank,grid)]
    alone=direct(R)
    gap=[r-e for r,e in zip(alone,extra)]
    assert min(gap)>=0 and extra[-1]==len(R)
    total=rank+[r+len(R) for r in grid[LIMIT+1:]]
    print(label,'grid',len(G),'remaining',len(R))
    print('extra',extra,'residual alone',alone,'gap',gap)
    print('rank',total)
    return total+[total[-1]]*(19-len(total))


data=[(tuple(map(int,p)),int(h)) for line in ROWS.read_text().splitlines()
      for p,h,c,m in [line.split()]]
Y={p for p,h in data}
assert len(Y)==len(data)==26376
assert all(tuple(-x%3 for x in p) in Y for p in Y)
sector={}
for x,s in product((1,2),repeat=2):
    sector[x,s]=run(f'x={x} s={s}',[(p,h) for p,h in data if (p[0],p[15])==(x,s)])
equal=run('equal',[(p,h) for p,h in data if p[0]==p[15]])
opposite=run('opposite',[(p,h) for p,h in data if p[0]!=p[15]])
full=run('pooled',data)


def double(H):
    return [v+w for v,w in zip(H,[0]+H)]


assert sector[1,1]==sector[2,2] and sector[1,2]==sector[2,1]
assert equal==double(sector[1,1]) and opposite==double(sector[1,2])
for i in (0,15):
    for x in (1,2):
        half=run(f'p[{i}]={x}',[(p,h) for p,h in data if p[i]==x])
        assert full==double(half)
assert full[:5]==[1,17,94,327,890]
separate=[sum(a) for a in zip(*sector.values())]
print('separate signs minus pooled',[a-b for a,b in zip(separate,full)])
print('type known minus pooled',[a+b-c for a,b,c in zip(equal,opposite,full)])
print('one sign known minus pooled',[2*a-b for a,b in zip(half,full)])
