"""Zero-free words, seed perturbations and two candidate amplification laws."""
from collections import Counter
from itertools import product
from pathlib import Path
import subprocess
import sys

def neg(w):
    return w.translate(str.maketrans('12','21'))

def grow(w):
    c=w[-1]
    return w[:-1]+neg(c)+c+neg(c)

def sample(roots,cap):
    roots=set(roots)
    words=sorted(roots|{neg(w) for w in roots})
    n=len(words[0])
    data=subprocess.check_output([sys.argv[1],str(n),str(cap)],
                                 input='\n'.join(words)+'\n',text=True)
    table={}
    for line in data.splitlines():
        w,d,e,p,m=line.split()
        table[w]=tuple(map(int,(d,e,p,m)))
    assert set(table)==set(words)
    return table

def scan(roots,cap):
    t=sample(roots,cap)
    ties={w:(p,m) for w,(d,e,p,m) in t.items() if 2*d==e}
    assert all(neg(w) in ties for w in ties)
    gaps={w:max(ties[neg(w)])-max(ties[w]) for w in roots
          if w in ties and ties[neg(w)]!=ties[w][::-1]}
    counts=Counter(gaps.values())
    print(len(roots),len(ties),len(gaps),sorted(counts.items()),flush=True)
    assert all(w.startswith('122') for w in gaps)
    return counts

def perturbations():
    seeds=['122111111','122111211','122112211','122211101','122211111',
           '122211212','122221101','122221111','122221212']
    out=set()
    for w in seeds:
        for i in range(1,10):
            for j in range(i,11):
                for a,b in product('012',repeat=2):
                    v=w[:i]+a+w[i:]
                    out.add(v[:j]+b+v[j:])
    return {w for w in out if '0' in w}

def chains():
    x,y='122111111','122211212'
    for k in range(5):
        scale=3**k
        t=sample([x,y],500*scale)
        expected=[426*scale,411*scale,423*scale,432*scale+1]
        for w,m in zip((x,neg(x),y,neg(y)),expected):
            d,e,p,q=t[w]
            assert (d,e,min(p,q),max(p,q))==(162*scale,324*scale,324*scale,m)
        print(k,x,y,expected,flush=True)
        x,y=grow(x),grow(y)

if __name__=='__main__':
    chains()
    if '--survey' in sys.argv:
        assert scan({'1'+''.join(x) for x in product('12',repeat=10)},1500)=={
            -45:2,-15:2,-12:2,-4:1,3:2,4:2,9:4,10:2,12:8,28:2}
        p=perturbations()
        assert len(p)==1177
        assert scan(p,1500)=={-15:2,-4:1,4:6,10:2,20:2}
