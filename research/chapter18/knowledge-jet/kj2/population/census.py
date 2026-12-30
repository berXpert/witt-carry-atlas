"""Read all parent rows and determine the minimum correction prefix per H head."""
import sys
from collections import Counter, defaultdict
from itertools import product
sys.path.insert(0, '../../../contact38')
from abstract import law


def suffixes():
    for b,a,c,p,q in product((1,2), repeat=5):
        s=(b-a-p)%3
        if s:
            hits=tuple(law(b,a,c,p,q,3-s,j) for j in (1,2))
            yield 3-b,s,hits


def census(data):
    tail=list(suffixes())
    assert len(tail)==24
    heads=defaultdict(set)
    times=Counter()
    for _ in range(320*32):
        for x,s,hits in tail:
            X,S,t,k,c,r,v=data.read(7)
            assert (X,S)==(x,s)
            assert (r,v) in {(109,0),(108,1),(108,2),(72,1),(72,2)}
            heads[x,s,k,c].add((r,t,hits))
            times[k,r]+=1
    assert not data.read()
    print('k (197 pooled) | offset 72 | offset 108 | zero through 108 or skipped')
    for k in sorted({k for k,r in times}):
        print(k,*(times[k,r] for r in (72,108,109)))
    return heads


def merge_signs(heads,tangent):
    groups=defaultdict(set)
    for (x,s,k,c),rows in heads.items():
        groups[x,s,k,c if tangent or k%2==0 else 0].update(rows)
    return groups


def lookup(rows,n):
    result=defaultdict(set)
    for r,t,hits in rows:
        result[min(r,n)].add((t,hits))
    return result


def lengths(groups):
    result=Counter()
    for (x,s,k,c),rows in sorted(groups.items()):
        for n in (0,73,109):
            if all(len(v)==1 for v in lookup(rows,n).values()):
                result[k,n]+=1
                if n:
                    print(x,s,k,c,n)
                break
        else:
            raise AssertionError((x,s,k,c))
    print('counts (k,length)', sorted(result.items()))
    print('maximum common cut',max(k+n for k,n in result))


def decoder(heads,cut):
    d=defaultdict(set)
    for (x,s,k,c),rows in heads.items():
        n=min(cut-k,73 if k==196 else 109)
        for r,t,hits in rows:
            key=x,s,k,c if k==196 else 0,r if r<n else 0
            d[key].add((t,hits))
    return d


with open(sys.argv[1],'rb') as data:
    heads=census(data)
for tangent in (False,True):
    print('tangent',tangent,'nonempty tests x s k head length')
    lengths(merge_signs(heads,tangent))
for cut in (299,300):
    table=decoder(heads,cut)
    print('cut',cut,'(answers,keys)',sorted(Counter(map(len,table.values())).items()))
    assert all(len(v)==1 for v in table.values())==(cut==300)
print('x s k H-trit-at-196 first-offset-or-zero | H[2268] | children')
for key,values in sorted(table.items()):
    (t,hits),=values
    print(*key,'|',t,'|',*hits)
