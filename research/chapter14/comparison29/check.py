"""C14.191. Exact parity filters, section pullbacks and C14.188 replays."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

here = Path(__file__).resolve().parent
archive = here.parent/'family28'
old = run_path(str(archive/'check.py'))
reduce3, restrict = old['reduce3'], old['restrict']


def edges(T):
    return sum(bool(T[i][j]) for i,j in combinations(range(len(T)),2))


def filter_terms(k):
    sign = (-1)**k
    low = (4-k)*(1+sign)
    exact = low*(6-k)*(8-k)
    pair = (2-k)*exact
    if k>=2:
        assert low <= 4*(k==2)
    if 0<=k<=9:
        assert pair==768*(k==0)
        if k>=2:
            assert exact==96*(k==2)
    return low,exact


def synthetic():
    assert Q(52,81)*Q(2,3)==Q(104,243)
    levels = list(map(Q,(".0004",".0006",".0008",".0010",".20",".21")))
    assert sum(levels)+Q("1.26")==Q("1.6728")<Q("1.932")
    assert 2*Q(5,8)*13>16 and Q(5,8)*7>Q("4.3")
    assert levels[-1]<Q(".28")<Q(2,7)
    assert 8-Q(".0005")-sum(levels[:4])>7
    for k in range(64):
        filter_terms(k)
    # Normalize two active deletion coordinates to lead the two relations.
    # The two remaining labels are 0=inactive, 1=A, 2=B.
    count = 0
    for i,j in product(range(3),repeat=2):
        P = [[-int(i==s),-int(j==s)] for s in (1,2)] + [[1,0],[0,1]]
        g = (1+(i==1)+(j==1))*(1+(i==2)+(j==2))
        for u in range(3):
            T = [[u*(x*w-y*z)%3 for z,w in P] for x,y in P]
            assert edges(T)==g*(u!=0)
            count += 1
    cells = Counter()
    for a,b in [(1,3),(2,2),(3,1)]:
        for d,e in product((0,1),repeat=2):
            if d>=a or e>=b:
                continue
            cells[d+e]+=1
    assert cells == Counter({0:3,1:4,2:1})
    # Multiplicity phase on the cleaned set. The squarefree term stays exact
    # even if the middle-double rows are sparse or absent.
    for a,b in product(range(1,8),repeat=2):
        for d,e in product((0,1),repeat=2):
            m = a+b+d+e
            if m>11 or d>=a or e>=b:
                continue
            k = m-2-d-e
            assert (-1)**k == (-1)**m*(1-2*d)*(1-2*e)
            assert (k==2)==(m==4+d+e)
            assert (k==0)==(m==2)
            assert (k==2 or (k-2)%8!=0)
    print("pullbacks",count,"cells by double count",*[cells[i] for i in range(3)])


def replay(file):
    counts = Counter()
    sizes = Counter()
    for row in old['rows'](archive/file):
        if len(row)!=15:
            continue
        a,b,_,d,_,P,E,Q,F,M = row[5:]
        ex = [v for p,v in zip(P+Q,E+F) if p not in row[3]]
        assert len(ex)==a+b and all(v==1 for v in ex)
        if min(a,b)<3:
            continue
        I = [0,1,a,a+1]
        if reduce3(restrict(M,I))!=4:
            continue
        J = [i for i in range(a+b) if i not in I]
        T = reduce3(restrict(M,I+J),4)
        k = len(T)-2
        assert 0<=k<=9 and reduce3(T)==k-d
        w = edges(T)
        assert w==sum(reduce3(restrict(T,S))==2 for S in combinations(range(len(T)),2))
        assert k>=2 or w==0
        if k==2:
            assert w==(a-2)*(b-2)*(d==0)
        lo,exact = filter_terms(k)
        sizes[k]+=1
        counts.update(rows=1,two=(k==0),four=(k==2),passes=(k==2 and d==0),
                      edge_passes=w*(k==2),signed=lo*w,cubic=exact*w,
                      indicator=lo*(w>0))
    assert counts['cubic']==96*counts['edge_passes']
    assert counts['signed']<=4*counts['edge_passes']
    assert counts['indicator']<=4*counts['passes']
    assert counts['rows']==sum(sizes.values())
    print(file,'orders 0..9',*[sizes[i] for i in range(10)])
    print("two four passes edge_passes signed cubic indicator",
          *[counts[j] for j in 'two four passes edge_passes signed cubic indicator'.split()])


synthetic()
for name in ('panel.txt','extra.txt'):
    replay(name)
