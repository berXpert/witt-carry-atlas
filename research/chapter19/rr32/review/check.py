"""RR32 independent audit by separate and joint dimensions of grid readings."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
cuts = Path(sys.argv[1])
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
load,chart,filtration,insert = (ops[k] for k in ('load','small_chart','filtration','insert'))
child = {}
for line in (root/'rr31/review/expected.txt').read_text().splitlines():
    case,_,_,size,_,_,*dims,_,total = line.split()
    dims = tuple(map(int,dims))
    assert len(dims)==11 and sum(dims)==int(total)
    child[case,int(size)] = dims


def check_box(pts,c,sign):
    # On the compulsory half every coordinate is linear in the sign
    # and the free trits. Grid linear forms restrict to multiples of x.
    m = 6+c//3
    box = [p for p in pts if chart(p)=='O' and p[0]*p[m+5]%3==sign]
    axes = [0,*range(11,m,3)]
    assert len(box)==len({tuple(p[i] for i in axes) for p in box})==2*3**(len(axes)-1)
    cols = [ops['pack'](col) for col in zip(*box)]
    basis = {}
    for i in axes:
        assert insert(basis,cols[i])
    assert all(not insert(basis.copy(),v) for v in cols)
    forms = [ops['restrictions'](p) for p in box]
    assert all(not f[-1] and p[m+6]==0 for p,f in zip(box,forms))
    assert len({tuple(p[0]*z%3 for z in f) for p,f in zip(box,forms)})==1


def grid(pts):
    # Filtration on every site, followed by projection onto selected columns.
    index = {p:1<<i for i,p in enumerate(pts)}
    bases = [list(K.values()) for C,K in filtration(pts)]
    assert len(bases[-1])==len(pts)

    @lru_cache(None)
    def dimensions(mask):
        size = bin(mask).count('1')
        dims = []
        for B in bases:
            if dims and dims[-1]==size:
                dims.append(size)
                continue
            rows = {}
            for a,b in B:
                insert(rows,(a&mask,b&mask))
            dims.append(len(rows))
        assert dims[-1]==size
        return tuple(dims)
    return index,dimensions


def run(case):
    c = int(case[:2])
    m = 6+c//3
    P = load(cuts/f'{c-3}.txt',132 if c==36 else 276)
    R = load(cuts/f'{c}.txt',276 if c==36 else 708)
    if case=='45-control':
        R = sorted(p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in R)
    for sign in (1,2):
        check_box(P,c-3,sign)
        check_box(R,c,sign)
    pi,rp = grid(P)
    ri,rr = grid(R)
    O,E,M = ([p for p in R if chart(p)==t] for t in 'OEM')
    file = root/'rr29/review'/('shifted.txt' if case=='45' else 'common.txt')
    small = [[(E+M)[int(i)] for i in line.split()] for line in file.read_text().splitlines()]
    hist,seen = Counter(),set()
    for sign,j,k,A in product((1,2),range(3),range(3 if c==45 else 1),range(3)):
        half = [p for p in O if p[0]*p[m+5]%3==sign]
        block = [p for p in O if p[0]*p[m+5]%3!=sign and p[11]==j*p[0]%3
                 and (c==36 or p[17]==k*p[0]%3)]
        pairs = [(b,h) for b,h in product(range(3),repeat=2) if h!=A] if case=='45' else [(None,None)]
        for (b,h),em in product(pairs,small):
            W = half+em+[p for p in block if p[m-1]==A*p[0]%3 or
                         (h is not None and p[m-1]==h*p[0]%3 and p[14]==b*p[0]%3)]
            mask = sum(ri[p] for p in W)
            assert len(set(W))==len(W)=={'36':74,'45':184,'45-control':182}[case]
            assert mask not in seen
            seen.add(mask)
            slices = [{p[:m-1]+p[m:-1] for p in W if -p[m-1]%3==r} for r in range(3)]
            sizes = tuple(map(len,slices))
            assert sum(sizes)==len(W)
            local = [rp(sum(pi[p] for p in S)) for S in slices]
            joint = rr(mask)
            image = child[case,sizes[0]]
            ob = tuple(sum(t)-j for t,j in zip(zip(*local),joint))
            cok = tuple(d-i for d,i in zip(ob,image))
            assert min(cok)==0 and cok[-1]==0
            hist[sizes,ob,cok] += 1
    assert len(seen)=={'36':378,'45-control':1134,'45':972}[case]
    ktrits = 2 if c==36 else 3
    floor = Counter()
    for exponents in product(range(3),repeat=ktrits):
        floor[sum(exponents)+1] += 2
        floor[sum(exponents)+2] += 1
    excess = {38:[],74:[],32:[1,1,1],68:[1,1,1],70:[4,3],66:[4,4,1],64:[4,4,1]}
    assert len(hist)==(3 if case=='45' else 2)
    for (sizes,ob,cok),n in sorted(hist.items()):
        extra = [0]+excess[sizes[0]]+[0]*10
        assert all(v==floor[i]+extra[i] for i,v in enumerate(cok))
        print(case,'sizes',*sizes,'minima',n)
        print('obstruction',*ob)
        print('cokernel',*cok,'sum',sum(cok))


for case in ('36','45-control','45'):
    run(case)
