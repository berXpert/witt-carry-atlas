from collections import defaultdict
import sys
from functools import lru_cache
from math import comb
from pathlib import Path

def read(n,path):
    for line in path:
        w,s,*rest=line.split()
        g=tuple(map(int,rest[:6]))
        m=int(rest[6])
        e=bytes(map(int,rest[7][:n-1133]))
        assert (int(s)*(m-g[1]))%3==int(w[-1])
        yield (int(s),*g),e,m,w


def power(i):
    return 1 if i%3 else 3*power(i//3)


@lru_cache(None)
def shifts(n,h):
    return [(i-1134,i+j*h-1134,comb(i,j)%3,j%2)
            for i in (1134,1188,1206,1212,1214,*range(1215,n+1))
            for j in range(1,(n-i)//h+1) if comb(i,j)%3]


@lru_cache(None)
def canonical(e):
    n=len(e)+1133
    supp=[(i,power(i)) for i,a in enumerate(e,1134) if a]
    def start(h):
        return min([i+k*h for i,k in supp]+[n+1])-1134
    candidates={e,bytes((a if j%2==0 else -a)%3 for j,a in enumerate(e))}
    h=1
    while start(h)<len(e):
        more=candidates.copy()
        end=start(h+1)
        for x in candidates:
            for c in (1,2):
                y=bytearray(x)
                for i,j,a,k in shifts(n,h):
                    y[j]=(y[j]+x[i]*a*(c if k else 1))%3
                more.add(bytes(y))
        best=min(more)[:end]
        candidates={x for x in more if x[:end]==best}
        h+=1
    return min(candidates)


def report(raw):
    profiles={}
    for (low,e),(m,w) in raw.items():
        c=canonical(e)
        assert len(c)==111
        profiles[low,e]=c
    for n in (1214,1233,1238,1239,1241,1242,1243,1244):
        table=defaultdict(dict)
        old=defaultdict(set)
        for (low,e),(m,w) in raw.items():
            old[low,e[:n-1133]].add(w[-1])
            key=low,profiles[low,e][:n-1133]
            table[key].setdefault((w[-1],m),w)
        bad=[p for p in table.values() if len(p)>1]
        print(n,len(old),sum(len(p)>1 for p in old.values()),len(table),len(bad))
        if n>=1242:
            for p in bad:
                print(*p.values())
    assert not bad
    return table


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    source=Path(__file__).with_name("census.txt")
    with source.open() as f:
        words={w:(low,e,m) for low,e,m,w in read(1244,f)}
    assert len(words)==1344
    raw={}
    print("E endpoint / raw / raw ambiguous / orbits / orbit ambiguous")
    with open(sys.argv[1]) as f:
        seen=set()
        for i,(low,e,m,w) in enumerate(read(1244,f)):
            n=i//1344
            assert w[:n]=="0"*n and w[n:] in words and w not in seen
            assert len(e)==111
            seen.add(w)
            l0,e0,m0=words[w[n:]]
            assert (low,e[:81],m)==(l0,e0[:81],m0)
            if n==0:
                assert e==e0
            a,b=raw.setdefault((low,e),(m,w))
            assert (a,b[-1])==(m,w[-1])
            if i==1343:
                print("no leading zeros")
                report(raw)
        assert len(seen)==133*1344
    print("all leading zeros")
    table=report(raw)
    print("trigger g486 g648 g702 g720 g726 g728 E-canonical M digit representative")
    for (low,e),values in sorted(table.items()):
        ((b,m),w),=values.items()
        print(*low,",".join(str(i)+"="+str(v) for i,v in enumerate(e,1134) if v) or "-",m,b,w)
