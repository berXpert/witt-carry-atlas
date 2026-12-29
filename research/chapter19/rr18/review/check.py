"""RR18. Independently recover all seven omissions from each weighted triple."""
from argparse import ArgumentParser
from array import array
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parents[2]
rr17 = run_path(str(root/'rr17/review/check.py'))
parse = lru_cache(maxsize=4096)(rr17['parse'])
image = rr17['image']
site_id = {p:i for i,p in enumerate(image)}
origin = rr17['origin']
available = defaultdict(set)
for p,h in image.values():
    available[origin(p)].add(p[14])


def omissions(residual, kappa):
    groups = defaultdict(list)
    for key in residual:
        p,h = image[key]
        assert h not in (32808,32814)
        groups[p[0],p[15],p[20]].append(p)
    result = []
    forced = 0
    for (x,s,w),sites in sorted(groups.items()):
        if len(sites)==3:
            continue
        p,q = sites
        assert origin(p)==origin(q)
        r, = {0,1,2}-{p[14],q[14]}
        forced += r not in available[origin(p)]
        assert (r not in available[origin(p)]) == (x==s and w!=0)
        result.append(str(r))
    assert len(result)==7 and forced==(2 if kappa else 4)
    return ''.join(result)


def digest(keys):
    return sha256(''.join(k+'\n' for k in sorted(keys)).encode()).hexdigest()


def support(points):
    return array('H',sorted(site_id[p] for p in points)).tobytes()


def audit(stream):
    keys = set()
    counts = Counter()
    full = set()
    supports = defaultdict(Counter)
    for first in stream:
        rows = [parse(s) for s in (first,stream.readline(),stream.readline())]
        case = rr17['label'](rows)
        allocation,k,_,_ = case.split()
        sites = set().union(*rows)
        residual = [p for p in sites if image[p][1]!=32808]
        assert len(residual)==23
        key = case+' '+omissions(residual,int(k))
        assert key not in keys, key
        keys.add(key)
        counts[case] += 1
        full.add(support(sites))
        supports[support(residual)][allocation] += 1
    assert digest(counts)==(root/'rr17/selections.txt').read_text().split()[-1]
    assert len(counts)==1944 and len(full)==len(keys)
    assert all(set(by_grid)=={'01','18','26'} and max(by_grid.values())==1
               for by_grid in supports.values())
    print('distinct case and omission keys',len(keys))
    print('distinct residual supports',len(supports))
    print('distinct full supports witnessed',len(full))
    print('rows checked including repeats',3*len(keys),'moments per row',5456)
    for k in '012':
        hist = Counter(n for case,n in counts.items() if case.split()[1]==k)
        print('kappa',k,'cases by number of tuples',sorted(hist.items()))
    print('sorted key SHA256',digest(keys))


if __name__=='__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('rows',type=Path)
    with parser.parse_args().rows.open() as stream:
        audit(stream)
