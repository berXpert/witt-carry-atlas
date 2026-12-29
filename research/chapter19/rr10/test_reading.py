"""Decide cubic readability on distinct RR8 jets, independent of multiplicity."""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import argparse

here = Path(__file__).resolve().parent
image = here.parent/'rr8/image/rows.txt'


def load():
    points,small,flats = {},defaultdict(list),defaultdict(dict)
    for line in image.read_text().splitlines():
        jet,h,L,n = line.split()
        points[jet] = int(h),int(L)
        if int(h)==32808:
            flats[jet[0],(int(jet[5])-int(jet[22]))%3][int(jet[22:],3)] = jet
        else:
            small[jet[0],jet[15],jet[3]].append(jet)
    planes = set()
    for group in small.values():
        pts = [tuple(map(int,p)) for p in group]
        live = set(pts)
        for a,b,c in combinations(pts,3):
            P = {tuple((u+i*(v-u)+j*(w-u))%3 for u,v,w in zip(a,b,c))
                 for i,j in product(range(3),repeat=2)}
            if len(P)==9 and P<=live:
                planes.add(tuple(sorted(''.join(map(str,p)) for p in P)))
    rows = []
    for line in (here/'rows.txt').read_text().splitlines():
        rows.append([(s[:30],int(s[-1])) for s in line.split()])
    return points,flats,planes,rows


def degree(values):
    # Interpolate one ternary coordinate at a time in the basis 1,t,t^2.
    a = list(values)
    for j in range(8):
        k = 3**j
        for start in range(0,len(a),3*k):
            for i in range(start,start+k):
                u,v,w = a[i],a[i+k],a[i+2*k]
                a[i+k],a[i+2*k] = (w-v)%3,(-u-v-w)%3
    return max((sum(i//(3**j)%3 for j in range(8)) for i,t in enumerate(a) if t),default=0)


def check(values,flats,planes,rows):
    failures = []
    for key,flat in sorted(flats.items()):
        d = degree(values[flat[i]] for i in range(3**8))
        if d>3:
            failures.append(('flat',key,'degree',d))
    for i,P in enumerate(sorted(planes),1):
        if sum(values[p] for p in P)%3:
            failures.append(('small plane',i))
    for i,row in enumerate(rows,1):
        y = sum(t*values[p] for p,t in row)%3
        if y:
            failures.append(('row',i,'pairing',y))
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file',nargs='?',type=Path,help='one trit per RR8 row, in table order')
    args = parser.parse_args()
    points,flats,planes,rows = load()
    if args.file:
        data = args.file.read_text().split()
        if len(data)!=len(points) or not set(data)<={'0','1','2'}:
            parser.error('expected 26376 whitespace-separated values in {0,1,2}')
        failures = check(dict(zip(points,map(int,data))),flats,planes,rows)
        if failures:
            print('No cubic. Failed checks:',len(failures),'First:',*failures[0])
            raise SystemExit(1)
        print('A cubic exists.')
        return
    if not __debug__:
        raise RuntimeError('enable assertions')
    assert len(planes)==20 and len(rows)==415 and len(flats)==4
    # Positive and negative controls on every large space.
    for d in (3,4):
        vals = {p:int(p[22])**2*int(p[23])**(d-2)%3 for p in points}
        bad = check(vals,flats,planes,rows)
        assert (not bad if d==3 else sum(t[0]=='flat' for t in bad)==4)
    for h in (32805,32808,32814,32832,32856,None):
        vals = {p:int(j==h) if h else L for p,(j,L) in points.items()}
        bad = check(vals,flats,planes,rows)
        assert all(f[0]=='row' for f in bad)
        assert bool(bad)==(h in (32832,32856,None))
        print(h or 'L','failed rows',len(bad),'pairings 387 and 389',
              *(sum(w*vals[p] for p,w in rows[i-1])%3 for i in (387,389)))


if __name__=='__main__':
    main()
