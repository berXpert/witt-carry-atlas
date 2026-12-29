"""Audit the RR14 triples and intersect every residual direction line with RR8."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parents[2]
reference = root/'rr14/rows.txt'
d = (0,)*14 + (1,) + (0,)*14 + (2,)


def translate(p, t):
    return tuple((i+t*j)%3 for i,j in zip(p,d))


def census():
    image = {}
    groups = defaultdict(set)
    for line in (root/'rr8/image/rows.txt').read_text().splitlines():
        key,depth,_,_ = line.split()
        p = tuple(map(int,key))
        assert len(p)==30 and p not in image
        image[p] = int(depth)
        if depth!='32808':
            g = (p[0],0,0) if depth=='32814' else (p[0],p[15],p[20])
            groups[g].add(p)
    assert len(image)==26376 and len(groups)==14
    assert sum(map(len,groups.values()))==132
    counts = Counter()
    for (x,s,w),group in groups.items():
        origins = {translate(p,-p[14]) for p in group}
        assert len(origins)==(18 if not s else 3)
        for origin in origins:
            line = {translate(origin,t) for t in range(3)}
            assert line.intersection(image)==line.intersection(group)
            n = len(line.intersection(image))
            assert n==(1 if not s else 2 if x==s and w else 3)
            counts[n]+=1
    print('residual d-lines by intersection size',sorted(counts.items()))
    return image, groups


def audit(rows, image, groups):
    sites = {tuple(map(int,token.split(':')[0])) for row in rows for token in row.split()}
    assert len(sites)==37 and sum(image[p]!=32808 for p in sites)==23
    occupied = {k: sites & pts for k,pts in groups.items() if sites & pts}
    print('groups',*(f'{x}{s}{w}={len(v)}' for (x,s,w),v in sorted(occupied.items())))
    assert sorted(map(len,occupied.values()))==[2]*7+[3]*3
    slopes = Counter()
    missing = Counter()
    for g,pts in occupied.items():
        for p,r in combinations(sorted(pts),2):
            du = (p[14]-r[14])%3
            assert du
            slope = tuple((i-j)*du%3 for i,j in zip(p,r))
            slopes[slope]+=1
        if len(pts)==2:
            p,r = pts
            third = tuple((-i-j)%3 for i,j in zip(p,r))
            assert third not in sites
            missing['on' if third in image else 'off']+=1
    for v,n in sorted(slopes.items()):
        print('normalized difference',''.join(map(str,v)),n)
    print('pair completions on image',missing['on'],'off image',missing['off'])
    return slopes,missing


if __name__=='__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('rows',nargs='?',type=Path,default=reference)
    path = parser.parse_args().rows
    run_path(str(root/'rr14/review/check.py'))['audit'](path)
    image,groups = census()
    rows = path.read_text().splitlines()
    for i in range(0,len(rows),3):
        print('triple',i//3+1)
        slopes,missing = audit(rows[i:i+3],image,groups)
        if path.resolve()==reference.resolve():
            assert len(rows)==9 and slopes=={d:16}
            assert missing=={'on':3,'off':4}
