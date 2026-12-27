"""What survives truncation of g? Prefix sweep with three observation models."""
from collections import defaultdict, Counter
from functools import lru_cache
from math import comb
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"orbits"))
from classify import canonical, power

@lru_cache(None)
def parent_orbit(p):
    # Same increasing-order substitutions as in orbits/classify.py.
    supp=[(i,power(i)) for i,x in enumerate(p,324) if x]
    def stop(h):
        return min([i+v*h for i,v in supp]+[415])-324
    choices={p,bytes(x*(-1)**i%3 for i,x in enumerate(p))}
    h=1
    while stop(h)<len(p):
        more=choices.copy()
        for q in choices:
            for c in (1,2):
                t=bytearray(q)
                for i,a in enumerate(q):
                    if a:
                        for j in range(1,(90-i)//h+1):
                            t[i+h*j]=(t[i+h*j]+a*comb(324+i,j)*c**j)%3
                more.add(bytes(t))
        end=stop(h+1)
        best=min(more)[:end]
        choices={x for x in more if x[:end]==best}
        h+=1
    return min(choices)


def main(path):
    raw,orbits=defaultdict(dict),defaultdict(dict)
    neg=None
    with open(path) as f:
        for n,line in enumerate(f,1):
            w,s,*r=line.split()
            low=(s,*r[:6],r[6],w[-1])
            e=bytes(map(int,r[7]))
            p=bytes(map(int,r[8]))
            assert len(e)==111 and len(p)==91
            raw[low,e].setdefault(p,w)
            orbits[low,canonical(e)].setdefault(parent_orbit(p),w)
            if not neg and p[81] and not any(e[1::2]):
                neg=w
    assert n==133*1344 and len(raw)==6374 and len(orbits)==684
    print("rows",n,"negation witness",neg)
    for label,table in (("raw",raw),("orbit",orbits)):
        print(label,len(table),"distinct extensions to 414",sorted(Counter(map(len,table.values())).items()))
        for j in range(404,415):
            bad=[g for g in table.values() if len({x[:j-323] for x in g})>1]
            print(j,len(bad))
            if bad and not any(len({x[:j-324] for x in g})>1 for g in bad):
                g=bad[0]
                print([(w,x[j-324]) for x,w in g.items()][:8])

if __name__=='__main__':
    main(sys.argv[1])
