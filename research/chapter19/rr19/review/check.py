"""RR19. Recover grid sextets from weighted rows without using the constructor."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]
rr18 = run_path(str(root/'rr18/review/check.py'))
image, origin, support = (rr18[k] for k in ('image','origin','support'))
known = set(check_output([sys.executable, '-B', str(root/'rr18/classify.py'), '--keys'],
                         text=True).splitlines())
assert len(known)==122472

# Check the full ternary line, even for cells where only two sites are used.
grid = {key:origin(p) for key,(p,h) in image.items() if h==32808}
sizes = Counter(grid.values())
assert len(sizes)==8748 and set(sizes.values())=={3}
line_ids = {p:i for i,p in enumerate(sorted(sizes))}
opposite = {i:line_ids[tuple(-a%3 for a in p)] for p,i in line_ids.items()}
cells = {i:(p[0],(p[5]-p[22])%3,p[8]) for p,i in line_ids.items()}
site_line = {key:line_ids[p] for key,p in grid.items()}


# Cache all RR8 monomial vectors during the large grid sweep.
packed = lru_cache(maxsize=len(image))(rr18['rr17']['packed'])
reduce_mod_3 = bytes(i%3 for i in range(256))


@lru_cache(maxsize=4096)
def parse(line):
    row = {}
    for token in line.split():
        key,v = token.split(':')
        assert key in image and key not in row and v in ('1','2')
        row[key] = int(v)
    assert 0<len(row)<=37
    # As in RR17, 37*2*2 < 256 precludes carries between monomials.
    total = sum(v*packed(image[key][0]) for key,v in row.items())
    assert total.to_bytes(5456,'little').translate(reduce_mod_3)==bytes(5456)
    return row


def check_grid(points,rows):
    groups = defaultdict(list)
    for key in points:
        groups[site_line[key]].append(key)
    assert sorted(map(len,groups.values()))==[2,2,2,2,3,3]
    assert all(opposite[i] in groups for i in groups)
    pattern = tuple(sorted(cells[i] for i in groups))
    assert len(set(pattern))==6
    for j,row in enumerate(rows):
        block,half = Counter(),Counter()
        for i,keys in groups.items():
            x,d,q = cells[i]
            assert sum(row.get(k,0) for k in keys)%3==0
            m = sum(row.get(k,0)*image[k][0][14] for k in keys)%3
            block[x,d] += m
            half[x] += q*m
        assert len(block)==4
        assert all((m+d*(j==2))%3==0 for (x,d),m in block.items())
        assert all(v%3==(j==1) for v in half.values())
    return pattern,tuple(sorted(groups))


def audit(stream):
    n = Counter()
    labels, sextets, supports, unions, patterns = (defaultdict(set) for _ in range(5))
    for line in stream:
        rows = [parse(s) for s in (line,stream.readline(),stream.readline())]
        case = rr18['rr17']['label'](rows)
        allocation,k,_,_ = case.split()
        sites = set().union(*rows)
        residual = {p for p in sites if p not in grid}
        assert len(sites)==37 and len(residual)==23
        key = case+' '+rr18['omissions'](residual,int(k))
        assert key in known
        points = sites-residual
        pattern,lines = check_grid(points,rows)
        n[allocation] += 1
        labels[allocation].add(key)
        sextets[allocation].add(lines)
        supports[allocation].add(support(points))
        unions[allocation].add(support(sites))
        patterns[allocation].add(pattern)
    assert n
    print('grid lines checked for closure',len(sizes))
    print('allocation witnesses RR18-keys cell-sets sextets grid-supports full-supports')
    for tag in sorted(n):
        print(tag,n[tag],*(len(d[tag]) for d in (labels,patterns,sextets,supports,unions)))
    print('distinct sextets across allocations',len(set().union(*sextets.values())))
    print('rows including repeats',3*sum(n.values()),'monomials per row',5456)


if __name__=='__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('rows',type=Path)
    with parser.parse_args().rows.open() as stream:
        audit(stream)
