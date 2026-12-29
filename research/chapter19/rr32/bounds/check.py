"""RR32. Universal nonrealizability and representative cokernel ranks."""
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
load,chart,filtration,pack,insert,mul = (
    ops[k] for k in ('load','small_chart','filtration','pack','insert','multiply'))


def profile(k):
    return [sum(sum(e)==d for e in product(range(3),repeat=k)) for d in range(11)]


def witness(half,m,k):
    indices = (11,14,17)[:k]
    cols = (0,*indices,m-1)
    box = set(product((1,2),*([range(3)]*(k+1))))
    assert len(half)==len(box)==len({tuple(p[i] for i in cols) for p in half}&box)
    assert all(p[m+6]==0 for p in half)
    table = list(filtration(half))
    assert len(table[1][0])==len(cols)+1  # affine span check

    def vector(i):
        return pack(p[i] for p in reversed(half))

    x,a = vector(0),vector(m-1)[::-1]
    assert not insert(table[1][1].copy(),x)
    b = profile(k)
    lower = [0]+[2*b[d-1]+(b[d-2] if d>=2 else 0) for d in range(1,11)]
    masks = [sum(1<<i for i,p in enumerate(half) if -p[m-1]%3==r) for r in range(3)]
    for d,(C,K) in enumerate(table):
        B = C.copy()
        for powers in product(range(3),repeat=k):
            deg = sum(powers)+1
            if deg>d or deg<d-1:
                continue
            v = x
            for i,r in zip(indices,powers):
                for _ in range(r):
                    v = mul(v,vector(i))
            assert not insert(K.copy(),v)
            for j in (1,2):
                v = mul(v,a)
                if deg+j>d:
                    assert insert(B,v)
        assert len(B)-len(C)==lower[d]
        for mask in masks:
            for x1,x2 in K.values():
                assert not insert(B,(x1&mask,x2&mask))
    return lower


def check(label):
    c = int(label[:2])
    k = 2 if c==36 else 3
    m = 6+c//3
    shift = label=='45'
    R = load(Path(sys.argv[1])/f'{c}.txt',276 if c==36 else 708)
    if label=='45-control':
        R = sorted(p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in R)
    O,E,M = ([p for p in R if chart(p)==t] for t in 'OEM')
    file = root/'rr29/review'/('shifted.txt' if shift else 'common.txt')
    em = [(E+M)[int(i)] for i in file.read_text().splitlines()[0].split()]
    b = profile(k)
    extra = [0,0]+[2*b[d-2]+(b[d-3] if d>=3 else 0) for d in range(2,11)]
    for sign in (1,2):
        H = [p for p in O if p[0]*p[m+5]%3==sign]
        lower = witness(H,m,k)
        assert lower==extra[1:]+[0]
        if sign==1:
            print(label,'forced bound',*lower)
        for A,C in ([(0,1),(1,0),(1,2)] if shift else [(0,None),(1,None)]):
            W = em+H+[p for p in O if p not in H and p[11]==0 and (c==36 or p[17]==0)
                     and (p[m-1]==A*p[0]%3 or (shift and not p[14] and p[20]==C*p[0]%3))]
            assert len(W)=={'36':74,'45-control':182,'45':184}[label]
            masks = [sum(1<<i for i,p in enumerate(W) if -p[m-1]%3==r) for r in range(3)]
            size = sum(not p[m-1] for p in W)
            h = {38:[],74:[],32:[1,2,2,1],68:[1,2,2,1],70:[0,1,1],
                 66:[0,2,3,1],64:[0,3,3,1]}[size]
            h = [0]+h+[0]*(10-len(h))
            child,parent = [],[]
            for d,(V,K) in enumerate(filtration(W)):
                L = {}
                for mask in masks:
                    for x,y in K.values():
                        insert(L,(x&mask,y&mask))
                join = V.copy()
                for v in L.values():
                    insert(join,v)
                parent.append(len(L)-len(K)-h[d])
                child.append(parent[-1]-extra[d])
                assert child[-1]==len(join)-len(V)>=lower[d]
            assert len(K)==len(W)
            print(label,sign,size,'child',*child)
            print(label,sign,size,'parent',*parent)


for label in ('36','45-control','45'):
    check(label)
