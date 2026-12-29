"""RR20. Expand residual labels and count grid cells with shifts aggregated."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parent.parent
F,units = range(3),(1,2)
tags = ('01','18','26')
image = {}
lines = defaultdict(dict)
for line in (root/'rr8/image/rows.txt').read_text().splitlines():
    key,depth,_,_ = line.split()
    p = tuple(map(int,key))
    assert key not in image
    image[key] = int(depth),p
    x,s,w,u = p[0],p[15],p[20],p[14]
    if depth not in ('32808','32814'):
        z = p[11] if x!=s and w else (p[29]+u)%3
        line = lines[(x,s,w),z]
        assert u not in line
        line[u] = key
assert len(image)==26376 and len(lines)==36


def recover(k,signs,labels,missing):
    groups = sorted((x,s,w) for x,s,w in product(units,units,F)
                    if s!=x or (k*x+w)%3)
    omissions = iter(map(int,missing))
    sites = set()
    for g,z in zip(groups,map(int,labels)):
        x,s,w = g
        triple = x!=s and signs[x*w%3]==x
        omit = None if triple else next(omissions)
        sites.update(lines[g,z][u] for u in F if u!=omit)
    assert len(sites)==23 and next(omissions,None) is None
    return frozenset(sites)


# For a fixed grid site, exactly one transverse vector reaches it on
# each compatible cell. The three common shifts visit it once per
# occupied position of that cell, regardless of the starting omission.
def grid_counts(tag,S):
    result = Counter()
    for j,s in product(units,F):
        t = -tags.index(tag)*j%3
        i,h = [a for a in F if a!=t]
        for e,f in product(units,repeat=2):
            if (S-(e-f)*(i-h))%3:
                continue
            for x in units:
                result[x,-j*x%3,s*x%3] += 2
                result[x,j*x%3,(s+i)*x%3] += 2+(x==e)
                result[x,j*x%3,(s+h)*x%3] += 2+(x==f)
    return result


def main():
    keys = check_output([sys.executable,'-B',str(root/'rr18/classify.py'),'--keys'],text=True)
    weights,grid,counts = Counter(),Counter(),Counter()
    seen = {}
    total = 0
    for line in keys.splitlines():
        tag,k,signs,labels,missing = line.split()
        signs = tuple(map(int,signs))
        S = sum(signs)%3
        weights[tag,S] += 1
        multiplicity = 4374*(6 if S==0 else 3)
        total += multiplicity
        suffix = line[3:]
        if tag=='01':
            sites = recover(int(k),signs,labels,missing)
            seen[suffix] = sites
            for site in sites:
                counts[site] += 3*multiplicity
        else:
            assert suffix in seen
    assert len(set(seen.values()))==len(seen)==40824
    assert total==2008846980 and sum(weights.values())==122472
    for (tag,S),n in weights.items():
        for cell,cost in grid_counts(tag,S).items():
            grid[cell] += n*cost
    assert len(grid)==12
    print('key','depth','piece','count',sep='\t')
    sums = Counter()
    for key,(depth,p) in sorted(image.items()):
        piece = 'G' if depth==32808 else 'R'
        value = grid[p[0],(p[5]-p[22])%3,p[8]] if piece=='G' else counts[key]
        assert 0<=value<=total
        sums[piece] += value
        print(key,depth,piece,value,sep='\t')
    assert sums=={'G':14*total,'R':23*total}


if __name__=='__main__':
    main()
