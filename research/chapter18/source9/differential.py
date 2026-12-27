"""Use a single intrinsic differential test instead of a canonical orbit label."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
data=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/"orbits/expected.txt"
labels = "s g486 g648 g702 g720 g726 g728 E1134 E1188 E1206 E1212 E1214 D".split()
def decode(key):
    s,u,v,w,_,_,_,r,p = key[:9]
    return s if key[-1] or ((u+v)%3==0 and w==r==p==0) else 3-s


rows = {}
groups = defaultdict(lambda: defaultdict(set))
for line in data.read_text().split("representative\n")[1].splitlines():
    *low,terms,m,b,w = line.split()
    e = dict(tuple(map(int,t.split("="))) for t in terms.split(",") if t!="-")
    d = min((i for i in e if i%3),default=1245)
    key=tuple(map(int,low))+tuple(e.get(i,0) for i in (1134,1188,1206,1212,1214))
    u=key[1]
    assert (int(m)-key[2])*key[0]%3==int(b)
    for i,(g,f,h) in enumerate(zip(key[1:7],(0,*key[7:]),(*key[7:],0))):
        if (v:=(g+u*f+h)%3):
            out=(int(b),i,-u*v%3)
            break
    else:
        raise ValueError("silent")
    bit = int(d<1245)
    assert decode(key+(bit,))==int(b)
    assert rows.setdefault(key+(bit,),out)==out
    groups[key][b].add(d)
print("windows",len(groups),"with D",len(rows))
assert len(groups)==422 and len(rows)==450
print("ambiguous low keys and differential orders by digit 1 / 2")
for k,r in sorted(groups.items()):
    if len(r)>1:
        assert r["1"].isdisjoint(r["2"])
        print("".join(map(str,k)),sorted(r["1"]),sorted(r["2"]))


def costs(size):
    items=tuple(rows)
    def enough(ids):
        tab={}
        for x in items:
            y=rows[x][:size]
            if tab.setdefault(tuple(x[i] for i in ids),y)!=y:
                return False
        return True

    @lru_cache(None)
    def depth(xs):
        if len({rows[x][:size] for x in xs})==1:
            return 0
        best=14
        for i in range(13):
            parts=defaultdict(list)
            for x in xs:
                parts[x[i]].append(x)
            if len(parts)>1:
                best=min(best,1+max(depth(tuple(v)) for v in parts.values()))
        return best

    for n in range(14):
        winners=[ids for ids in combinations(range(13),n) if enough(ids)]
        if winners:
            break
    print("digit" if size==1 else "joint","fixed",n,"sets",len(winners),"adaptive",depth(items))
    for ids in winners:
        print(*(labels[i] for i in ids))


costs(1)
costs(3)

if len(sys.argv)>2:
    with open(sys.argv[2]) as raw:
        for n,line in enumerate(raw,1):
            word,s,*rest=line.split()
            e=tuple(map(int,rest[7][:111]))
            hit=int(any(x and i%3 for i,x in enumerate(e,1134)))
            key=(int(s),*map(int,rest[:6]),*(e[i] for i in (0,54,72,78,80)),hit)
            assert decode(key)==rows[key][0]==int(word[-1])
        assert n==133*1344

# A fixed list of raw coefficients, without computing canonical forms.
prefix = (0,1,2,3,4,5,6,7,8)
possible = defaultdict(set)
early = {}
for k,(b,_,_) in rows.items():
    t = tuple(k[i] for i in prefix)
    possible[t].add(b)
    if k[-1]:
        assert b==k[0]
    else:
        assert early.setdefault(t,b)==b
probes = set()
for k,values in groups.items():
    t = tuple(k[i] for i in prefix)
    if len(possible[t])>1:
        assert early[t]==3-t[0]
        probes.update(i for i in values.get(str(t[0]),()) if i<1245)
print("fixed upper",len(prefix)+len(probes),"late E degrees",*sorted(probes))
