"""RR31. Check the whole child quotient and the ranks of simultaneous restrictions."""
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
load,chart,filtration,insert,pack,mul,plus = (
    ops[k] for k in ('load','small_chart','filtration','insert','pack','multiply','plus'))


def coeffs(rows):
    return [len(C)-len(K) for C,K in rows]


def test(label):
    c = int(label[:2])
    m = 6+c//3
    shift = label=='45'
    cuts = Path(sys.argv[1])
    R = load(cuts/f'{c-3}.txt',132 if c==36 else 276)
    Q = coeffs(filtration([p for p in R if chart(p)=='O']))
    D = coeffs(filtration(R))
    P = load(cuts/f'{c}.txt',276 if c==36 else 708)
    if label=='45-control':
        P = sorted(p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in P)
    assert {p[:m-1]+p[m:-1] for p in P}==set(R)
    table = list(filtration(P))
    child = coeffs(table)
    assert len(table[-1][1])==len(P)
    assert Q[-2:]==[0,0]
    assert child==[d+q+r for d,q,r in zip(D,[0]+Q,[0,0]+Q)]

    def col(i):
        return pack(p[i] for p in reversed(P))

    a = col(m-1)[::-1]
    X,Y,v = col(5),col(8),col(14)
    b = plus(plus(col(m-1),col(2*m-1)),col(m+(9 if c==36 else 10)))
    assert not insert(table[1][1].copy(),b)
    assert not insert(table[2][1].copy(),mul(a,Y))
    assert not insert(table[2][1].copy(),mul(X,plus(a,v) if shift else a))
    assert not insert(table[3][1].copy(),mul(a,mul(a,a)))

    # Construct both signs of an example of every profile using RR29.
    O,E,M = ([p for p in P if chart(p)==t] for t in 'OEM')
    file = root/'rr29/review'/('shifted.txt' if shift else 'common.txt')
    em = [(E+M)[int(i)] for i in file.read_text().splitlines()[0].split()]
    cases = [(0,1),(1,0),(1,2)] if shift else [(0,None),(1,None)]
    for A,C in cases:
        for sign in (1,2):
            W = em+[p for p in O if p[0]*p[m+5]%3==sign or (
                p[11]==0 and (c==36 or p[17]==0) and
                (p[m-1]==A*p[0]%3 or (shift and not p[14] and p[20]==C*p[0]%3)))]
            assert len(W)=={'36':74,'45':184,'45-control':182}[label]
            assert all((p[m-1]+p[2*m-1]+p[m+(9 if c==36 else 10)])%3==0 for p in W)
            masks = [sum(1<<i for i,p in enumerate(W) if -p[m-1]%3==j) for j in range(3)]
            local = list(filtration(W))
            assert coeffs(local)==child
            dims = []
            for (V,K),d in zip(local,child):
                # Add all grid equations independently on each slice.
                B = {}
                for mask in masks:
                    for x,y in K.values():
                        insert(B,(x&mask,y&mask))
                before = len(B)
                for f in V.values():
                    insert(B,f)
                dims.append(d-(len(B)-before))
            size = sum(not p[m-1] for p in W)
            h = {38:[],74:[],32:[1,2,2,1],68:[1,2,2,1],
                 70:[0,1,1],66:[0,2,3,1],64:[0,3,3,1]}[size]
            zQ = [0]
            for q in Q:
                zQ.append(q-zQ[-1])
            assert zQ[-1]==0
            expected = [i+j+k for i,j,k in zip(([0]+h+[0]*11)[:len(child)],[0]+zQ,[0,0]+Q)]
            assert expected==dims
            if sign==1:
                print(label,'zero slice',size,'full kernel',*dims,'total',sum(dims))


for case in ('36','45-control','45'):
    test(case)
