"""RR17. Independently recover pattern and line labels from full witnesses."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parents[2]
image = {}
for line in (root/'rr8/image/rows.txt').read_text().splitlines():
    key,h,_,_ = line.split()
    assert len(key)==30 and set(key)<={'0','1','2'} and key not in image
    image[key] = tuple(map(int,key)),int(h)
assert len(image)==26376
directions = [v for v in product(range(3),repeat=3) if next(filter(bool,v),0)==1]
allocations = {}
for line in (root/'rr14/allocations.txt').read_text().splitlines():
    number,_,tag,*counts = line.split()
    if tag.startswith('witness-'):
        costs = tuple(sum(int(n) for n,t in zip(counts,directions)
                          if sum(i*j for i,j in zip(d,t))%3) for d in directions)
        allocations[costs] = number
assert set(allocations.values())=={'01','18','26'}

# One byte per monomial. Each new monomial is formed by appending its
# largest variable index, allowing repeated indices in the same iteration.
times = [bytes(i*k%3 for i in range(256)) for k in range(3)]


@lru_cache(maxsize=2048)
def packed(p):
    parts = [b'\x01',b'',b'',b'']
    for x in p:
        for k in range(1,4):
            parts[k] += parts[k-1].translate(times[x])
    assert list(map(len,parts))==[1,30,465,4960]
    return int.from_bytes(b''.join(parts),'little')


def parse(line):
    weights = {}
    for token in line.split():
        key,value = token.split(':')
        assert key in image and key not in weights and value in ('1','2')
        weights[key] = int(value)
    assert 0<len(weights)<=37
    # No byte overflows, since the largest sum is 37*2*2=148.
    total = sum(v*packed(image[k][0]) for k,v in weights.items())
    assert total.to_bytes(5456,'little').translate(times[1])==bytes(5456)
    return weights


def origin(p):
    return p[:14]+(0,)+p[15:29]+((p[14]+p[29])%3,)


# Certify the one-trit naming convention over the full ordinary residual set.
lines = defaultdict(dict)
for p,h in image.values():
    if h not in (32808,32814):
        x,s,w = p[0],p[15],p[20]
        base = origin(p)
        code = base[11] if x!=s and w else base[29]
        group = lines[x,s,w]
        assert group.setdefault(base,code)==code
assert len(lines)==12 and all(len(g)==3 and set(g.values())=={0,1,2} for g in lines.values())


def label(rows):
    sites = set().union(*rows)
    assert len(sites)==37
    grid,groups = [],defaultdict(list)
    abc = [[0]*3 for _ in rows]
    for key in sites:
        p,h = image[key]
        col = tuple(row.get(key,0) for row in rows)
        if h==32808:
            grid.append(col)
            continue
        assert h!=32814
        x,s,w,u = p[0],p[15],p[20],p[14]
        groups[x,s,w].append(p)
        for z,r in zip(col,abc):
            r[0] += z*p[8]*u*u
            r[1] += z*p[8]*u
            r[2] += z*p[5]*u
    assert [[n%3 for n in r] for r in abc]==[[1,0,0],[0,1,0],[0,0,1]]
    assert len(grid)==14 and len(groups)==10
    costs = tuple(sum((a*i+b*j+c*k)%3!=0 for i,j,k in grid)
                  for a,b,c in directions)
    allocation = allocations[costs]
    units = (1,2)
    kappa, = [k for k in range(3) if all((x,x,(-k*x)%3) not in groups for x in units)]
    signs = []
    for h in range(3):
        a, = [x for x in units if len(groups.get((x,3-x,x*h%3),()))==3]
        signs.append(a)
    ternary = []
    for (x,s,w),pts in sorted(groups.items()):
        if s==x:
            assert (w+kappa*x)%3 and len(pts)==2
        else:
            assert s==3-x and len(pts)==2+int(signs[w*x%3]==x)
        # Intercept at u=0. The intersection may omit this point.
        base, = {origin(p) for p in pts}
        ternary.append(lines[x,s,w][base])
    return f"{allocation} {kappa} {''.join(map(str,signs))} {''.join(map(str,ternary))}"


def main(path):
    keys = set()
    counts = Counter()
    with path.open() as stream:
        for line in stream:
            rows = [parse(s) for s in (line,stream.readline(),stream.readline())]
            key = label(rows)
            assert key not in keys, key
            keys.add(key)
            counts[key.rsplit(' ',1)[0]] += 1
    assert keys
    print('distinct pattern and selection keys',len(keys))
    print('vanishing monomial sums',3*5456*len(keys))
    print('patterns by number of selections',sorted(Counter(counts.values()).items()))
    print('sorted key SHA256',sha256(''.join(k+'\n' for k in sorted(keys)).encode()).hexdigest())


if __name__=='__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('rows',type=Path)
    main(parser.parse_args().rows)
