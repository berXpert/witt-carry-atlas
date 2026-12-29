"""Exact ratio multiplicities and first simultaneous coverage of two low pairs."""
from pathlib import Path
from collections import Counter
exec(Path('language42.py').read_text().split('a=classify(map')[0])
assert len(masks)==97
exec("def quotient"+Path("image41.py").read_text().split("def quotient")[1].split("def propagate")[0])
def live(s):
    _,v,(a,b)=s
    return any(v) and a==b!=0

def index(s):
    (_,Y),v,(a,b)=s
    return states.index((l*Y[0]%3,*split(v),a))

def deficit(s,n):
    return n-max(i for i,x in enumerate(s[0][0]) if x)

def source(mask):
    z={states[i][0] for i in range(48) if mask>>i&1}
    assert len(z)==1
    return z.pop()

zero=[int(not source(mask)) if mask else 0 for mask in masks]
def layer(front):
    nxt=Counter()
    for (end,i,z),n in front.items():
        for t in edges[i]:
            if masks[t]:nxt[end,t,z+zero[i]]+=n
    return nxt
def histogram(front,c):
    hist=Counter()
    for (end,i,z),n in front.items():
        mass=sum(c[s] for s in range(48) if masks[i]>>s&1)<<z
        if mass:hist[end,mass]+=n
    return hist

front=Counter((i,i,0) for i in range(48))
for j in range(1,13):
    front=layer(front)
    if j==3:short=front
    totals=Counter()
    for (end,i,z),n in front.items():totals[end]+=n
    assert list(map(int,Path('image41.txt').read_text().splitlines()[5+j].split()[1:]))==[j,sum(totals.values()),min(totals.values()),max(totals.values())]
print('subset sizes',sorted(Counter(bin(s).count('1') for s in masks).items()))
for l in units:
    words=[s for s,w in low['initial'](seeds,l,10) if live(s)]
    cache={}
    for n in range(3,11):
        words=[t for s in words for pair in low['pairs'] if live(t:=low['advance'](s,pair,cache))]
        if n==6:base=words
        if n==7:prefix=words
    for D in (1,2,4):
        actual=Counter()
        for s in words:
            if deficit(s,10)!=D:continue
            (X,Y),v,o=s
            d=10-D
            actual[index(s),quotient(Y[d:d-5:-1],X[d:d-5:-1])]+=1
        c=Counter(index(s) for s in prefix if deficit(s,7)==D)
        assert Counter((i,k) for (i,r),k in actual.items())==histogram(short,c)
        print('raw',l,D,sorted(Counter(actual.values()).items()))
        cover={((X[:3],Y[:3]),v,o) for (X,Y),v,o in base if deficit(((X,Y),v,o),6)==D}
        for n in range(6,81):
            if len(cover)==48*81:break
            last=len(cover)
            cover={t for s in cover for pair in low['pairs'] if live(t:=low['advance'](s,pair,cache))}
        assert len(cover)==48*81
        print('full',l,D,n,last,len(cover))
        c=Counter(index(s) for s in base if deficit(s,6)==D)
        for _ in range(17):c=Counter({h:sum(c[i]*r.count(h) for i,r in enumerate(rows)) for h in range(48)})
        assert min(c.values())>0
        h=histogram(front,c)
        stat=Counter()
        for (end,m),k in h.items():stat[m]+=k
        for _ in range(12):c=Counter({h:sum(c[i]*r.count(h) for i,r in enumerate(rows)) for h in range(48)})
        assert sum(m*k for m,k in stat.items())==sum(c.values())
        print('j12',l,D,sum(stat.values()),len(stat),min(stat),max(stat),sum(c.values()))
